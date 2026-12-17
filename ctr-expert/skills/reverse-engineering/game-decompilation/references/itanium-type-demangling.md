# Itanium C++ type demangling — substitutions & ground-truth verification

Task: decode RTTI typeinfo-name strings (the `_ZTS…` payload) and any bare `<type>` from a C++ binary. This reference carries the full algorithm and the verification workflow — real RTTI with repeated types hits substitutions constantly.

Spec: Itanium C++ ABI §5.1.10 "Compression" + the `<type>` grammar in §5.1. Download once and grep: `curl -sL https://itanium-cxx-abi.github.io/cxx-abi/abi.html -o abi.html` (strip tags to read it). The rules below were verified against g++/c++filt output, not just the spec — where they differ, the verified rule wins.

## Grammar dispatch (recursive descent on first char)

| Char | Meaning |
|------|---------|
| `N…E` | nested name: `<len><name>` components until `E`, join `::` |
| `P` / `R` | postfix `*` / `&` — recurse, then append |
| `K` / `V` | `const` / `volatile` — render POSTFIX, c++filt order: `char const*` |
| `A <size> _ <type>` | array — size digits come BEFORE the underscore (`A16_c` → `char[16]`) |
| single letter | builtin: `v w b c a h s t i j l m x y f d e` |
| `S` + [a-z] | standard abbreviation: `St`=std, `Sa`=allocator, `Sb`=basic_string, `Ss`=string (full char-traits instantiation), `Si`/`So`/`Sd`=basic_istream/ostream/iostream |
| `S` + [0-9A-Z_] | substitution reference (below) |
| `I…E` | template args, join `,` — nest arbitrarily (`vector<int,allocator<int>>` ends with three `E`s) |

`<seq-id>` is base-36 (digits + A–Z): `S_` = entry 0, `S0_` = 1, `SA_` = 11, `S10_` = 37. A fixed 2-char slice breaks on multi-digit ids — scan the id properly.

## Substitutions: a dictionary built while parsing, not a static table

The decoder must reproduce the encoder's registration decisions exactly. Every added or missed registration point shifts all later indices, and `S2_` then silently resolves to the wrong type (or out of range). Verified rules:

1. **Left-to-right; components before the composite they are part of.** `PN3ns11AE` registers `N3ns1E` (ns1), then `N3ns11AE` (ns1::A), then `PN3ns11AE` (the pointer) — so a repeated pointer param is `S1_` (g++ emits `_Z1fPN3ns11AES1_` for `f(ns1::A*, ns1::A*)`).
2. **Prefix-state substrings include the leading `N`.** Store `N3ns1E`, never `3ns1E` — dropping the N shifts the dictionary by the number of prefixes and corrupts every later index. This is the silent-corruption failure mode.
3. **Dedup, append-only.** The full nested name registers twice (once as the last prefix state, once as the type itself); dedup keeps indices aligned with the encoder.
4. **Fully-qualified cv types are candidates — including qualified builtins.** `const ns1::A` registers (g++ `_Z2k2PKN3ns11AES2_`: S1_ is `KN3ns11AE`, S2_ the pointer); even `Kc` registers (`_Z1fPKcS0_` demangles; `S1_` after a lone `PKc` is rejected). Bare builtins are NOT. Implementation: consume the whole cv-run at once (`KV…` order-independent) so only the complete qualification registers — never a partial subset (`const foo` inside a `const volatile foo` type is not a separate entity).
5. **Template prefixes register BEFORE their args.** `N::T<int,int>` registers `N::T` first, then the instantiated id. Spec oracle `_ZN1N1TIiiE2mfES0_IddE` → `N::T<int,int>::mf(N::T<double,double>)` with S_=N, S0_=N::T, S1_=N::T<int,int>, S2_=N::T<double,double>.
6. **A plain reference is not re-registered; a reference with new template args is** (the instantiated id is a new entity).
7. **GCC's component form for a substituted template-id is `N S0_ I<args>E E`** — a subref inside a nested name (`_Z1gN1N1SIiEENS0_IdEE`), not the bare `S0_I<args>E` the spec example shows. Both forms exist; handle both.

## Verification recipe (ground truth from real compilers)

Never trust spec text or memory alone — generate and check:

1. **Ground-truth symbols:** write a small probe `.cpp` with the type patterns, then `g++ -S -o - probe.cpp | grep -E '^\s*\.(globl|weakext)'`. Real encoder output is the definitive evidence for dictionary order.
2. **Bare type strings:** c++filt passes them through unchanged; wrap as `_ZTS<type>` to get `typeinfo name for <type>`.
3. **Echo-back behavior:** c++filt prints the input unchanged when demangling fails (out-of-range substitution, bad grammar). Assert POSITIVELY on the demangled form; for negative probes (out-of-range `S_`), assert the echo differs from the demangled form.
4. **Probe pitfalls:**
   - Top-level cv on a by-value parameter is dropped by the language (`void k(A, const A)` mangles as if both params were `A`) — use pointer-to-qualified (`ns1::A const*`) to test cv substitution.
   - Count `I…E`/`N…E` closers when hand-writing fixtures: `std::vector<int, std::allocator<int>>` is `NSt6vectorIiSaIiEEE` (three E's). A malformed fixture fails the parser, not the test design.
5. **Normalize before diffing:** strip spaces (`std::vector<int, std::allocator<int> >` vs `int>>`).

## Verified test battery

Cross-checked against c++filt (`_ZTS` for bare types, full `_Z…` names from g++ for sequences):

```
N6netapp12subscription19SubscriptionManagerE      -> netapp::subscription::SubscriptionManager
PKc                                               -> char const*
NSt6chrono8durationIlEE                           -> std::chrono::duration<long>
NSt6vectorIiSaIiEEE                               -> std::vector<int,std::allocator<int>>
A16_c                                             -> char[16]
PN3ns11AES1_                                      -> ns1::A*, ns1::A*
PN6netapp12subscription19SubscriptionManagerES2_  -> ...SubscriptionManager*, ...SubscriptionManager*
N1N1SIiEENS0_IdEE                                 -> N::S<int>, N::S<double>          (GCC N S0_ I..E E form)
N1N1TIiiEES0_IddE                                 -> N::T<int,int>, N::T<double,double> (spec form)
PKN3ns11AES2_                                     -> ns1::A const*, ns1::A const*
PVKN3ns11AES2_                                    -> ns1::A const volatile*, ...     (V before K — cv set unordered)
PKcS0_                                            -> char const*, char const*
N3ns11AENS_1BE                                    -> ns1::A, ns1::B
N6netapp5StateEPKS0_                              -> netapp::State, netapp::State const*
```

Out-of-range references (`S3_` with an empty dictionary) must raise loudly, never misparse.
