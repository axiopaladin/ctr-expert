# 3DS ARM11 Kernel Objects

Reference of 3DS ARM11 kernel object classes: struct layouts, offsets, sizes, flags, ownership and handle semantics. Listed offsets are N3DS-only unless stated otherwise. All values as documented on 3dbrew.

**Common inherited headers** (omitted from per-object tables below):

- `KAutoObject` (size `0x8`): `0x0` u32 vtable ptr; `0x4` u32 reference count. Reference-counted; destroys itself when no references remain.
- `KSynchronizationObject extends KAutoObject` (size `0x14`): `0x0` vtable; `0x4` refcount; `0x8` u32 count of KThreads that sync with this object (number of nodes in the linked list below); `0xC` KLinkedListNode* first node of syncing KThreads; `0x10` KLinkedListNode* last node.

## KProcess

`class KProcess extends KSynchronizationObject and KSendableInterruptEvent;`

Size: `0x270` (N3DS) / `0x268` bytes (O3DS post 8.x) / `0x260` bytes (O3DS pre 8.x); `0x4D8` bytes on ARM9. Only the `KProcessHwInfo` member instance changed; the definition remains identical in all cases. Inherits the sync-object header at `0x0`–`0x10`.

| Offset | Type | Description |
|---|---|---|
| `0x14` | KSendableInterruptEvent | Interrupt event (*this) sent to terminate the process |
| `0x1C` | KProcessHwInfo | Process hardware/context info (segmentation etc.) |
| `0x68` | u32 | Total size of all Thread Context pages owned by threads of this process |
| `0x6C` | u32 | Number of KThreadLocalPages used by this KProcess |
| `0x70` | KLinkedListNode* | First node in list of KThreadLocalPages |
| `0x74` | KLinkedListNode* | Last node in list of KThreadLocalPages |
| `0x78` | u32 | Unknown |
| `0x7C` | s32 | Ideal processor for this process |
| `0x80` | KDebug* | KDebug object created from svc `0x60` to debug the process |
| `0x84` | KResourceLimit* | Pointer to resource limits for process |
| `0x88` | u8 | Normally 1 = open/available; 2 = exiting/closing; 3 = exited/closed |
| `0x89` | u8 | Process affinity mask |
| `0x8A` | u16 | Unused, alignment |
| `0x8C` | s16 | Number of threads which belong to this process |
| `0x8E` | s16 | Max number of threads which can belong to this process; always 0 |
| `0x90` | 0x10-bytes | SVC access control mask from exheader kernel descriptors; copied to the Thread Context area when creating threads (actual data the SVC-handler checks for SVC-access-control) |
| `0xA0` | u32[4] | Interrupt flags — 32 interrupts per word, 4 words, `0x80` interrupts total, divided evenly across 4 words |
| `0xB0` | u32 | Kernel flags from the exheader kernel descriptors |
| `0xB4` | u16 | Handle table size from exheader kernel descriptors; when 0, handle table is stored in WRAM |
| `0xB6` | u16 | Kernel release version field, from the exheader kernel descriptors |
| `0xB8` | KCodeSet* | Pointer to KCodeSet instance |
| `0xBC` | u32 | Process id; always begins at `0x0` for the first process |
| `0xC0` | s64 | Process creation time as tick count |
| `0xC8` | KThread* | Pointer to the process's main thread |
| `0xCC` | u32[4] | Interrupt enabled flags — 32 interrupts per word, 4 words, `0x80` total |
| `0xDC` | KProcessHandleTable | Data for tracking and using all of the KProcess's handles |
| `0x234` | u32 | Unused (everything from here up is set to 0 on creation, 0 written again during process creation, never used again) |
| `0x238`,`0x240`,`0x248`,`0x250`,`0x258`,`0x260`,`0x268` | u64 | Unused |

### KProcessHandleTable

| Offset | Type | Description |
|---|---|---|
| `0x0` | HandleDescriptor* | Pointer to the process's handle table |
| `0x4` | s16 | Max number of handles that can be open at once — usually `0x200` |
| `0x6` | s16 | Highest count of handles that have been open at once |
| `0x8` | HandleDescriptor* | Pointer to the next open HandleDescriptor entry in the handle table |
| `0xC` | s16 | Total handles used by this KProcess |
| `0xE` | s16 | Current number of handles in use |
| `0x10` | KObjectMutex | Mutex |
| `0x18` | HandleDescriptor[0x28] | Small handle data table internal to the KProcess, only used in certain processes without an external handle descriptor table in FCRAM; all zeros in most processes |

### HandleDescriptor

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Handle info |
| `0x4` | u32 | Pointer to the kernel object that the handle references |

Handle info u32: high byte = remainder from the pointer to the next entry that originally occupied the handle table entry (unused). Byte 2 = class type token (from firmware 9.0 onward) or lowest byte of the `char*` pointing to the class type name (before 9.0). Lower halfword = handle number of the current handle, taken from the total handle count for the owning KProcess.

On table creation each handle data table entry is populated with a pointer to the next entry; when a new handle is created that pointer moves into offset `0x8` of the KProcessHandleTable for generation of the next handle. The returned handle is `(handle_index | (handle_total << 15))` — index into the handle data table OR'd with total handle count `<< 15` — passed back to the application and used to look up the HandleDescriptor entry.

## KThread

`class KThread extends KSynchronizationObject, KTimeableInterruptEvent, KSendableInterruptEvent and KSchedulableInterruptEvent;` Size `0xB0` bytes. Inherits sync header `0x0`–`0x10`.

| Offset | Type | Description |
|---|---|---|
| `0x14` | KTimeableInterruptEvent | Used to suspend threads (*this) |
| `0x24` | KSendableInterruptEvent | Interrupt event (*this) sent to terminate a thread, except in the case just below |
| `0x2C` | KSchedulableInterruptEvent | Interrupt event (*this) scheduled by the IRQ handler when the thread should terminate (*this) |
| `0x34` | u8 | Scheduling mask |
| `0x35` | u8 | Set to 1 when a thread is woken from `svcSendSyncRequest` due to the ServerSession endpoint closing down |
| `0x36` | s8 | Indicates that the thread shall terminate |
| `0x37` | u8 | Error translating parameters in the command buffer during an IPC call |
| `0x38` | KDebugThread* | Pointer to KDebugThread used with the current KThread |
| `0x3C` | u32 | Base thread priority |
| `0x40` | u32 | Pointer to object the KThread is waiting on (timer, event, session, etc.) |
| `0x44` | Result | Status for object above |
| `0x48` | KObjectMutex* | Locking kernel mutex |
| `0x4C` | u32 | Arbitration address |
| `0x50` | KLinkedListNode* | First node in list of objects this thread is waiting on |
| `0x54` | KLinkedListNode* | Last node in list of objects this thread is waiting on |
| `0x5C` | KMutexLinkedList* | Set in some very specific circumstances |
| `0x60` | u32 | Count of KMutex objects this thread is using |
| `0x64` | KLinkedListNode* | First node in list of KMutex objects this thread is using |
| `0x68` | KLinkedListNode* | Last node in list of KMutex objects this thread is using |
| `0x6C` | s32 | Dynamic thread priority |
| `0x70` | s32 | Processor that created the thread ("first ran"); processor the thread is running in |
| `0x74` | KPreemptionTimer* | Points to `KResourceLimit+0x60` (holds available CPU time in ticks), or NULL |
| `0x7C` | u8 | Thread is alive |
| `0x7D` | u8 | Thread has been terminated |
| `0x7E` | u8 | Thread affinity mask (depends on svc-call vs. kernel creation) |
| `0x80` | KProcess* | Process the thread belongs to (virtual address) |
| `0x84` | u32 | Thread id |
| `0x88` | u32* | Ptr to svc mode register storage for KThread inside the thread context |
| `0x8C` | u32* | End-address of the thread context page in the `0xFF4XX000` region; if page starts at `0xFF401000`, this ptr is `0xFF402000`. Thread context page: thread svc stack, svc mode registers, VFP exception register |
| `0x90` | s32 | Ideal processor (processorid value from `svcCreateThread`) |
| `0x94` | void* | Ptr to Thread Local Storage |
| `0x98` | void* | Ptr to Thread Local Storage in FCRAM via kernel vmem |
| `0xA0` | KThreadLinkedListNode | Previous and next scheduled threads |
| `0xA8` | KThreadLinkedList* | Linked list of scheduled threads that has stolen it, or 0 if in normal list |
| `0xAC` | s32 | Priority to restore after sleep if suspended, otherwise -1 |

Declarations: `struct KThreadLinkedList { KThread *first, *last; };` and `struct KThreadLinkedListNode { KThread *prev, *next; };`

### Thread Scheduling Mask

Low nibble (enum): 0 = not scheduled; 1 = scheduled; 2 = being terminated. High nibble (bitfield): 0 = nothing special; `0x8` (bit 3) = thread has been debug-locked. A thread is scheduled *iff* its full scheduling mask is exactly 1, allowing transparent debug-(un)locking.

### Thread Affinity Mask

Created via SVC 8 (CreateThread), creation type 3: CPU ID `-2` (exheader core) → mask = affinity mask from owner KProcess. CPU ID `-1` (any core) → `0xF` on New3DS, `0x3` on Old3DS. Otherwise mask = `(1 << cpu_id) | 1`.

Created by the kernel (creation types 0-2): -1/-2 checks skipped; mask always `(1 << cpu_id) | 1`.

## KDebug

`class KDebug extends KSynchronizationObject and KSendableInterruptEvent;` Size `0xA0` bytes. Inherits sync header `0x0`–`0x10`.

| Offset | Type | Description |
|---|---|---|
| `0x14` | KSendableInterruptEvent | Process termination event |
| `0x1C` | u8 | An ATTACH PROCESS event has been signaled to this object |
| `0x1D` | u8 | Debug string length >> 31, always 0 |
| `0x1E` | u8 | A debug event is currently being signaled to this object |
| `0x1F` | u8 | Parent process is paused (`svcBreakDebugProcess`). `svcContinueDebugEvent` ignores all debug events other than EXIT PROCESS; some other debug SVCs return an error |
| `0x20` | DebugEventType | Type of the latest debug event |
| `0x24` | u32 | Unknown, probably unused |
| `0x28` | KThread* | Thread having exclusive access to this object |
| `0x2C` | u32 | Debug event flags set by `svcContinueDebugEvent`. Bit0: no exception dumps if set. Bit1+: report EXCEPTION (bypassed for svc `0xFF`), SCHEDULE, SYSCALL, MAP events respectively |
| `0x30` | u32 | Stop point type that caused the event: 0 = svc `0xFF`, 1 = breakpoint, 2 = watchpoint (else not updated) |
| `0x34` | u32 | Count of KEventInfo nodes to fetch with `svcGetProcessDebugEvent` |
| `0x38` | KLinkedListNode* | First node in KEventInfo list for `svcGetProcessDebugEvent` |
| `0x3C` | KLinkedListNode* | Last node in that list |
| `0x40` | u32 | Count of KEventInfo nodes to fetch with `svcContinueDebugEvent` |
| `0x44` | KLinkedListNode* | First node in KEventInfo list for `svcContinueDebugEvent` |
| `0x48` | KLinkedListNode* | Last node in that list |
| `0x4C` | KProcess* | Parent process |
| `0x50` | KThread* | Current KThread — thread being debugged |
| `0x54` | KThread* | Thread using ContinueDebugEvent |
| `0x58` | s32 | CPU core of thread using ContinueDebugEvent |
| `0x5C` | u32 | Count of KDebugThread nodes associated with this KDebug object |
| `0x60` | KLinkedListNode* | First node in KDebugThread list |
| `0x64` | KLinkedListNode* | Last node in KDebugThread list |
| `0x68` | u32 | List size; KLinkedList of all KThread instances of the parent process: currently running threads first, then others, by core then by dynamic priority |
| `0x6C` | KLinkedListNode* | First node in the above list |
| `0x70` | KLinkedListNode* | Last node in the above list |
| `0x74` | KRecursiveLock | Recursive lock |
| `0x7C` | KThread* | Current KThread — used in `svcBreak` |
| `0x80` | u8 | Cleared when an EXCEPTION debug event was (attempted to be) signaled (even when bit2 of the debug flag is clear) |
| `0x81` | u8 | An EXCEPTION debug event was signaled |
| `0x82` | u8 | All threads should be unlocked |
| `0x83` | u8 | An EXCEPTION debug event different from USER_BREAK was continued while the process was paused |
| `0x84` | u8 | A USER_BREAK debug event was continued while the process was paused |
| `0x85` | u8 | The KProcess instance it belongs to has exited (normally ?) |
| `0x86` | u8 | The KProcess instance it belongs to has been terminated |
| `0x87` | u8 | `svcBreak` used and not yet handled by `svcContinueDebugEvent`, with type != (UN)LOAD_RO |
| `0x88` | u32* | Register dump |
| `0x8C` | u32 | Exception type |
| `0x90` | u16 | Number of "EXCEPTION" events encountered (0 or 1) |
| `0x92` | u16 | ID of the invalid SVC that was attempted |
| `0x94` | u16 | Total debug events awaiting `svcContinueDebugEvent` |
| `0x96` | u16 | Number of EXIT PROCESS events awaiting `svcContinueDebugEvent` |
| `0x98` | const char* | Debug string |
| `0x9C` | u32 | Debug string length |

## KEventInfo

Size `0x38` bytes. Converted to `struct DebugEventInfo` by `svcContinueDebugEvent`.

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Event type |
| `0x4` | u32 | Current KThread ID |
| `0x8` | u32 | Flags. In all observed cases bit0 means `svcContinueDebugEvent` must be called (except EXIT PROCESS, which needs it even if this bit is clear) |
| `0xC` | u8 | ATTACH PROCESS/THREAD: 1 if attached by `svcDebugActiveProcess`, else 0 (always 1 for processes) |
| `0xD` | u8 | Equal to bit0 of field `0x8` in all observed cases (same continue semantics as `0x8`) |
| `0xE` | bool | Ignore continue |
| `0xF` | u8 | Event handled, should be deleted |
| `0x10` | union | Event-specific data (slightly different from DebugEventInfo) |

Event-specific data:

- ATTACH PROCESS: `KProcess*` Process.
- ATTACH THREAD: u32 creator thread ID (0 if attached by `svcDebugActiveProcess`); void* thread local storage; u32* entrypoint = .text load address of the parent process.
- EXIT THREAD/PROCESS: u32 exit reason.
- EXCEPTION: u32 exception type; u32 exception address; u32 exception category (4 = DEBUGGER BREAK, 3 = USER BREAK, 2 = STOP POINT, 1 = DATA ABORT/UNALIGNED DATA ACCESS/UNDEFINED SYSCALL, 0 otherwise); union of type-specific data:
  - UNDEFINED INSTRUCTION/PREFETCH ABORT/DATA ABORT/UNALIGNED DATA ACCESS/UNDEFINED SYSCALL/STOP POINT: u32 fault information (Fault Address Register for watchpoints, DATA ABORT and UNALIGNED DATA ACCESS; attempted SVC ID for UNDEFINED SYSCALL; else 0); u32 stop point type (0 = svc `0xFF`, 1 = breakpoint, 2 = watchpoint).
  - USER BREAK: u32 break reason; u32[2] user-provided parameters for debug reasons, or 0.
  - DEBUGGER BREAK: s32[4] IDs of the attached process's threads running on each core at the `svcBreakDebugProcess` call, or -1 (only first 2 values meaningful on O3DS).
- SCHEDULE IN/OUT: u64 clock tick; u32 CPU ID; u32[5] unknown; u32 (?) event info, apparently 0.
- SYSCALL IN/OUT: u64 clock tick; u32 syscall ID.
- OUTPUT STRING: u32 string address; u32 string size.
- MAP: u32 mapped address; u32 mapped size; u32 MemoryPermission; u32 MemoryState.

## KThreadContext

Size `0x1000` bytes (1 page) per thread, in the `0xFF4XX000` region. Context address stored in KThread `0x88` (u32*, svc mode register storage) and `0x8C` (u32*, end-address of the page).

KThread offset `0x88` points to offset `0xF50` in the thread context; `0x8C` points to the page end. The kernel refers to the page by subtracting from the end instead of adding from the beginning.

| Offset | Type | Description |
|---|---|---|
| `0xF38` (page_end - `0xC8`) | u32[4] | SVC access control data copied from KThread's owner process |
| `0xF48` (page_end - `0xB8`) | u8[4] | Debug info read by the SVC handler. [0]: bit0 reschedule; bit1 switch context — if non-zero, depending on currentThread->shallTerminate, send thread exit debug events after handling valid/authorized SVCs (except `0xFF`); cleared after handling; bit2 lock debug features. [1]: "Allow debug" flag from process exheader — if set, {r0-r7, r12, lr_svc} pushed (always for invalid/unauthorized SVCs / SVC `0xFF`); needed for `svcGetThreadContext`/`svcSetThreadContext` outside exception handling (incl. hardware breakpoints); if lr_svc is 1 in this frame, registers reloaded from it (used with `svcBreak`, svc `0xff`). [2]: ? [3]: ID of SVC being handled (reset to 0 when done) |
| `0xF50` (page_end - `0xB0`) | u32[10] | SVC mode registers, r4-r11, r13, r14 |
| `0xF78` | f64[16] | VFP registers aliased as 16 double precision 64-bit registers |
| `0xFF8` | u32 | FPEXC — floating point exception register, stored/loaded on context switches |
| `0xFFC` | u32 | FPSCR — floating point status and control register |

Context-switch sequence: load FPEXC; save LR to r1 (return to main scheduling/context-switching function); load r4-r11, SP, LR; branch back to r1 preserving the reloaded LR into the newly switched-to thread's context; disable interrupts; check if that core's KScheduler needs switching again and exit if not; otherwise run the scheduler again and repeat.

## KResourceLimit

`class KResourceLimit extends KAutoObject;` Size `0x74` bytes. 4 KResourceLimit objects on the kernel heap, one per category specified by the exheader's resource limit category specifier in the exheader ARM11 Local System Capabilities.

| Offset | Type | Description |
|---|---|---|
| `0x8` | s32 | Max Priority |
| `0xC` | s32 | Max commit |
| `0x10` | s32 | Max thread |
| `0x14` | s32 | Max event |
| `0x18` | s32 | Max mutex |
| `0x1C` | s32 | Max semaphore |
| `0x20` | s32 | Max timer |
| `0x24` | s32 | Max shared memory |
| `0x28` | s32 | Max address arbiter |
| `0x2C` | s32 | Max CPU time |
| `0x30` | s32 | Current Priority |
| `0x34` | s32 | Current commit |
| `0x38` | s32 | Current thread |
| `0x3C` | s32 | Current event |
| `0x40` | s32 | Current mutex |
| `0x44` | s32 | Current semaphore |
| `0x48` | s32 | Current timer |
| `0x4C` | s32 | Current shared memory |
| `0x50` | s32 | Current address arbiter |
| `0x54` | s32 | Current CPU time |
| `0x58` | KObjectMutex | Mutex |
| `0x60` | KPreemptionTimer | Preemption timer for the current core |

KPreemptionTimer:

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Max CPU time in ticks for preemption type 0 (default) |
| `0x4` | u32 | Current timer (in watchdog timer ticks) |
| `0x8` | u32 | Last remembered watchdog timer counter value |
| `0xC` | u32 | Max CPU time in ticks for preemption type 1 |

`svcSetResourceLimitValues` with limit 1000 for CPU time must be called first to set up globals and KTimeableInterruptEvent instances; another call actually enables preemption. Preemption type 0 (default): preempts threads on core1, allowing them to run only 2ms * (timeLimit / 100). Type 1: seems borked — intended to preempt all cores but seems to only preempt the kernel thread running the preemptor itself and threads on core1 (time slice: 12.5ms * (timeLimit / 100)). "Firm" dev consoles switch types via `svcKernelSetState` type 6.

## KScheduler

`class KScheduler extends KSchedulableInterruptEvent;` Size `0x228` bytes. One KScheduler per core.

| Offset | Type | Description |
|---|---|---|
| `0x0` | void** | Pointer to vtable |
| `0x4` | KSynchronizationObject* | Inherited field. Unused |
| `0x8` | u32 | Count for thread switch attempts — only added to if a context switch function runs but exits because the scheduler is locked by another thread |
| `0xC` | bool | Context switch needed |
| `0xD` | bool | Context switch started during interrupt |
| `0xE` | bool | Trigger CPU cross-core interrupt (interrupt 8) |
| `0xF` | bool | Post-interrupt rescheduling needed |
| `0x10` | s16 | Scheduler core number |
| `0x12` | s16 | Count of threads currently managed by this scheduler |
| `0x14` | u32 | Bit field for high priority threads (0-31) |
| `0x18` | u32 | Bit field for low priority threads (32-63) |
| `0x1C` | KThread* | Scheduler's idle thread (runs when no other runnable thread is available) |
| `0x20` | KThreadLinkedList | Linked list of threads managed by this KScheduler |
| `0x28` | ThreadSchedulePrioList[64] | List of KThread pair structs by priority |

KScheduler instances map to SGI #8; the handler returns 1 (triggering post-interrupt rescheduling and context switch like other non-NULL handlers) and does nothing else. The second virtual method is stubbed. Each KThread priority has a linked list of KThread pointers below the KScheduler object; each pointer pair is 1 entry per priority. Priority bit fields run MSB→LSB = high→low priority (bit 31 of the high field = priority 0, bit 0 = priority 31); set when a KThread of that priority is added for scheduling, cleared when the last KThread of that priority's list is removed.

## KCacheMaintenanceInterruptEvent

`class KCacheMaintenanceInterruptEvent extends KBaseInterruptEvent` — data cache (L2C not included) and instruction cache maintenance; only one instance. Size `0x4C` bytes (N3DS) / `0x34` bytes (O3DS).

| Offset | Type | Description |
|---|---|---|
| `0x0` | void** | Pointer to vtable |
| `0x4` | u8 | Cache operation |
| `0x5` | u8 | Do operation asynchronously (used when processes are running for ranges >= `0x200` bytes) |
| `0x6` | s8 | Number of cores still doing cache maintenance |
| `0x7` | u8 | Padding |
| `0x8` | KThread* | Thread operating on the object |
| `0xC` | void* | Start address (when applicable) |
| `0x10` | void* | End address (when applicable) |
| `0x14` | KThreadLinkedListNode* | Related to `KThread+0xA0` |
| `0x18` | KThreadLinkedList* | `KThread+0xA8` of the current thread |
| `0x1C` | KAsyncCacheMaintenanceInterruptEvent[n cores] | Used when field `0x5` is 1 |

Operations (any other value → kernel panic): 4 = invalidate data cache range; 5 = clean data cache range; 6 = clean and invalidate data cache range; 7 = invalidate instruction cache range (also flushes entire branch target cache and prefetch buffer); 8 = invalidate entire data cache; 9 = clean entire data cache; 10 = clean and invalidate entire data cache; 11 = invalidate entire instruction cache (also flushes branch target cache and prefetch buffer).

KAsyncCacheMaintenanceInterruptEvent (extends KSchedulableInterruptEvent, size `0xC`): `0x0` vtable; `0x4` KSchedulableInterruptEvent* next interrupt event; `0x8` const KThread* — thread woken up by the first virtual function doing the actual cache maintenance, same for all.

## KSession

`class KSession extends KAutoObject;` Size `0x4C` bytes. Fields: `0x0` vtable, `0x4` refcount, `0x20` KThread* X?, `0x24` KThread* Y?, `0x2C` KThread* Z?. It seems X=Y=Z; X, Y, Z can be NULL.

Structure for at least 5.0.0-11 NATIVE_FIRM upward (KAutoObject, KServerSession, KClientSession sequentially), size `0x4C` bytes:

| Offset | Member | Type | Description |
|---|---|---|---|
| `0x0` | KAutoObject | u32 | vtable |
| `0x4` | | u32 | Reference count |
| `0x8` | KServerSession | u32 | vtable |
| `0xC` | | u32 | Reference count |
| `0x10` | | u32 | KLinkedListNode count for sync threads |
| `0x14` | | KLinkedListNode* | First node of threads syncing with this object |
| `0x18` | | KLinkedListNode* | Last node of threads syncing with this object |
| `0x1C` | | KSession* | Pointer to parent session |
| `0x20` | | KThread* | Last stolen KThread during sync request — current thread when KServerSession code runs during svc; noted in `KThread+0xA8` too |
| `0x24` | | KThread* | First stolen KThread during sync request |
| `0x28` | | KThread* | KThread that originated the session |
| `0x2C` | KClientSession | u32 | vtable |
| `0x30` | | u32 | Reference count |
| `0x34` | | u32 | KLinkedListNode count for sync threads |
| `0x38` | | KLinkedListNode* | First node of threads syncing with this object |
| `0x3C` | | KLinkedListNode* | Last node of threads syncing with this object |
| `0x40` | | KSession* | Pointer to parent session |
| `0x44` | | u32 | Session status |
| `0x48` | | KClientPort* | Associated client port inside parent KPort |

Session status: 1 = open; 2 = closed by client; 3 = closed by server?

## KClassToken

Size `0x5` bytes: `0x0` const char* pointer to kernel type string; `0x4` u8 kernel object descriptive bitflags. Each kernel object type has a token verifying that an object of a certain type can perform a requested function.

Bitflags: bit 0 = can synchronize; bit 1 = is interruptible; bits 2-7 = (undocumented).

Bit values per class (bits b7..b0):

| Bits | Value | Class |
|---|---|---|
| `00000000` | `0x0` | KAutoObject |
| `00000001` | `0x1` | KSynchronizationObject |
| `00011111` | `0x1F` | KEvent |
| `00101111` | `0x2F` | KSemaphore |
| `00110101` | `0x35` | KTimer |
| `00111001` | `0x39` | KMutex |
| `01001101` | `0x4D` | KDebug |
| `01010101` | `0x55` | KServerPort |
| `01011001` | `0x59` | KDmaObject |
| `01100101` | `0x65` | KClientPort |
| `01101000` | `0x68` | KCodeSet |
| `01110000` | `0x70` | KSession |
| `10001101` | `0x8D` | KThread |
| `10010101` | `0x95` | KServerSession |
| `10011000` | `0x98` | KAddressArbiter |
| `10100101` | `0xA5` | KClientSession |
| `10101000` | `0xA8` | KPort |
| `10110000` | `0xB0` | KSharedMemory |
| `11000101` | `0xC5` | KProcess |
| `11001000` | `0xC8` | KResourceLimit |

## KFIQInterruptEvent

`class KFIQInterruptEvent extends KSynchronizationInterruptEvent` Size `0x10` bytes. Interrupt event for SGI #15 — the only private interrupt bindable via `svcBindInterrupt`.

SGI #15 goes to both core0 and core1, but there is one KFIQInterruptEvent instance for all cores, fields set by `svcBindInterrupt`. Once bound on one core it can't be bound on others (`0xD8A007FC`, "already exists", returned). Usually bound by dmnt or the debugger sysmodules. `svcBindInterrupt` doesn't check the process's exheader flags for that interrupt at all. First virtual method returns `event->interruptEvent`; second calls the corresponding second method of that interrupt event.

Bit1 of PDN_FIQ_CNT is set when handling a FIQ and when unbinding SGI #15 via `svcUnbindInterrupt`; cleared after the associated event has been signaled, and when `svcBindInterrupt` is used for SGI #15.

| Offset | Type | Description |
|---|---|---|
| `0x0` | void** | Pointer to vtable |
| `0x4` | KSynchronizationInterruptEvent* | Next interrupt event; linked list can contain cycles. Unused? |
| `0x8` | KEvent* | Associated event bound with `svcBindInterrupt` |
| `0xC` | u8 | Level-high active ("rising edge") = `event->isManualClear`; must be false with `svcBindInterrupt` |
| `0xD` | u8 | Unknown? Must be true when the event is signaled with "level-high active"/"is manual clear" false; set to 1 afterwards |
| `0xE` | u8[2] | Padding |

## KCoreContext

Size `0x9000` bytes (effective `0x6000`); one instance per core; current core's instance aliased at `0xFFFF1000`.

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32[0x400] | N/A (unmapped memory) |
| `0x1000` | u32[0x1000] | L1 translation table (TTB1); unused part used as stack for exception modes other than supervisor |
| `0x5000` | u32[0x400] | N/A |
| `0x6000` | KThreadContext | Context for the scheduler's thread |
| `0x7000` | u32[0x400] | N/A |
| `0x8000` | KCoreObjectContext | Currently used objects, below |

KCoreObjectContext (size `0x1000` bytes):

| Offset | Type | Description |
|---|---|---|
| `0x0` | KThread* | Current thread for this core |
| `0x4` | KProcess* | Current process for this core |
| `0x8` | KScheduler* | Current scheduler for this core |
| `0xC` | KSchedulableInterruptEventLinkedList* | Current instance for this core |
| `0x10` | KThread* | Last thread having encountered an exception for this core (used when dumping FPU registers) |
| `0x14` | u8[4] | Padding ? |
| `0x18` | KThread | Scheduler thread instance |
| `0xC8` | KScheduler | Scheduler instance |
| `0x2F0` | KSchedulableInterruptEventLinkedList | KSchedulableInterruptEventLinkedList instance |
| `0x300` | u8[0x874] | Unused ? |
| `0xB74` | u32[0x123] | Unknown stack |

## KPort

`class KPort extends KAutoObject;` Size `0x48` bytes.

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Pointer to vtable |
| `0x4` | u32 | Reference count |
| `0x8` | u32 | Pointer to KServerPort vtable |
| `0xC` | u32 | KServerPort reference count |
| `0x10` | u32 | Node count for threads |
| `0x14` | KLinkedListNode* | First node of threads syncing with this object |
| `0x18` | KLinkedListNode* | Last node of threads syncing with this object |
| `0x1C` | u32 | Node count for sessions |
| `0x20` | KLinkedListNode* | First node of KServerSessions associated with this port |
| `0x24` | KLinkedListNode* | Last node of KServerSessions associated with this port |
| `0x28` | KPort* | Pointer to parent KPort |
| `0x2C` | u32 | Pointer to KClientPort vtable |
| `0x30` | u32 | KClientPort reference count |
| `0x34` | u32 | Node count for threads |
| `0x38` | KLinkedListNode* | First node of threads syncing with this object |
| `0x3C` | KLinkedListNode* | Last node of threads syncing with this object |
| `0x40` | s16 | Current connection count to port |
| `0x42` | s16 | Max connection count to port |
| `0x44` | KPort* | Pointer to the parent port object |

## KTimerAndWDTManager

`class KTimerAndWDTManager extends KSchedulableInterruptEvent` Size `0x28` bytes. Interrupt event for SGIs #29 and #30 (timer and watchdog timer interrupts); tracks system uptime and manages KTimeableInterruptEvent instances. The handler updates counter attributes and returns 0 if called with interruptID = 31 (or any invalid interruptID) (watchdog timer underflow), otherwise does nothing and returns the object itself (timer interrupt). One instance only (everything uses core1's timer/watchdog timer).

| Offset | Type | Description |
|---|---|---|
| `0x0` | void** | Pointer to vtable |
| `0x4` | KSynchronizationInterruptEvent* | Next interrupt event of type KSchedulableInterruptEvent; linked list can contain cycles |
| `0x8` | u32 | Watchdog timer underflow counter |
| `0xC` | u32 | Previous value of the underflow counter |
| `0x10` | KTimeableInterruptEvent | Subclass instance tracking all KTimeableInterruptEvent instances; also keeps system uptime in CPU ticks, updated each time an instance is added to its list |
| `0x20` | KRecursiveLock | Recursive lock |

## KTimer

`class KTimer extends KSynchronizationObject and KTimeableInterruptEvent;` Size `0x3C` bytes. Inherits sync header `0x0`–`0x10`.

| Offset | Type | Description |
|---|---|---|
| `0x14` | KTimeableInterruptEvent | Interrupt event (*this) used with KTimerAndWDTManager holding desired time point (relative to CPU power-on) in CPU ticks; incremented at each interval |
| `0x24` | u8 | Timer is signaled |
| `0x25` | u8 | Timer reset type (one shot, sticky, pulse) |
| `0x26` | u16 | From 11.3.0-36: set to 0 before removing the timer from the KTimerAndWDTManager queue, set to 1 just after |
| `0x28` | s64 | Interval in nanoseconds |
| `0x30` | s64 | Current value in nanoseconds: current system uptime + user-specified time offset, updated at each interval |
| `0x38` | KProcess* | Owner |

Negative intervals and time offsets are considered null.

## KCodeSet

`class KCodeSet extends KAutoObject;` Size `0x64` bytes.

| Offset | Type | Description |
|---|---|---|
| `0x8` | KCodeSetMemDescriptor | Memory section info for .text |
| `0x1C` | KCodeSetMemDescriptor | Memory section info for .rodata |
| `0x30` | KCodeSetMemDescriptor | Memory section info for .data |
| `0x44` | u32 | Total .text pages |
| `0x48` | u32 | Total .rodata pages |
| `0x4C` | u32 | Total RW pages (.bss + .data) |
| `0x50` | u64 | Process name as 8-byte string |
| `0x58` | u16 | ? |
| `0x5A` | u16 | ? |
| `0x5C` | u64 | TitleID |

KCodeSetMemDescriptor — sections too large for available memory blocks are split across multiple blocks with a KBlockInfo each:

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Start address (virtual) |
| `0x4` | u32 | Total pages |
| `0x8` | u32 | KBlockInfo count |
| `0xC` | KLinkedListNode* | First node in list of objects |
| `0x10` | KLinkedListNode* | Last node in list of objects |

## KProcessHwInfo

Struct inside KProcess, starts at `KProcess+0x1C`. Size `0x4C` bytes (N3DS); offsets above `0x8` are N3DS-only.

| Offset | Type | Description |
|---|---|---|
| `0x0` | KObjectMutex | Mutex |
| `0x8` | u32[n cores] | TLB entries for process needing invalidation on core(i) |
| `0x18` | u32 | KMemoryBlock count for KProcess |
| `0x1C` | KLinkedListNode* | First node in list of KMemoryBlocks |
| `0x20` | KLinkedListNode* | Last node in list of KMemoryBlocks |
| `0x24` | u32 | Unknown |
| `0x28` | u32 | Unknown |
| `0x2C` | void* | Translation table base |
| `0x30` | u8 | Context ID |
| `0x31` | bool | Global TLB flush needed |
| `0x32` | bool | Process is the current running game/app |
| `0x34` | u32 | Unknown |
| `0x38` | void* | End of userland memory for process |
| `0x3C` | void* | Linear memory start for process (since 8.0.0-18) |
| `0x40` | u32 | Unknown (since 8.0.0-18) |
| `0x44` | u32 | MMU table size |
| `0x48` | u32* | Pointer to the MMU table in kernel FCRAM vmem |

## KInterruptEventMailbox

Size `0x14` bytes. Only two instances. Mailbox 1: pointers to KProcess instances (as KSendableInterruptEvent), handling thread priority 0. Mailbox 2: pointers to KThread instances (as KSendableInterruptEvent) and DMA-related interrupt events, handling thread priority 16.

The handling thread executes the handler function (first virtual function, then removes the event from the list) of all KSendableInterruptEvent instances the mailbox contains; when the list is empty it sets the mailbox's "is busy" flag and unschedules itself.

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Mailbox ID |
| `0x4` | KSendableInterruptEvent* | First interrupt event |
| `0x8` | KSendableInterruptEvent* | Last interrupt event |
| `0xC` | u8 | Mailbox is busy (and not empty) |
| `0xD` | u8[3] | Padding |
| `0x10` | KThread* const | Kernel thread handling this object |

## KUserBindableInterruptEvent

`class KUserBindableInterruptEvent extends KSchedulableInterruptEvent` Size `0xC` bytes. Abstract base for KEvent and KSemaphore, used with `svcBindInterrupt`. Semaphores cannot be bound to level-high ("rising edge") active interrupts. For public interrupts (anything other than SGI #15), `svcBindInterrupt` sets the flag that the interrupt shall be disabled after each time it is received. The second virtual function re-enables the interrupt (using the interrupt ID) and signals the object; for KSemaphore this also increments the semaphore's count.

| Offset | Type | Description |
|---|---|---|
| `0x0` | void** | Pointer to vtable |
| `0x4` | KSynchronizationInterruptEvent* | Next interrupt event, usually KSchedulableInterruptEvent; linked list can contain cycles |
| `0x8` | s32 | Interrupt ID, -1 by default |

## KBlockInfo

Size `0x8` bytes: `0x0` u32 pointer to memory section start in FCRAM (kernel vmem addresses); `0x4` u32 page count.

KBlockInfo objects start with the FS KProcess on the kernel heap and continue in order. Each KProcess gets 3 or more KBlockInfo objects for (in order) .text pointer and page count, .rodata pointer and page count, .data pointer and page count. Apps needing more space than available in a block get multiple KBlockInfo objects per section.

On destruction, per-page reference counts are updated. At the beginning of base memory, the first `0x20000` bytes make up `0x8000` words; each word is the reference count for 1 page of FCRAM, in order from beginning to end. Pages are checked for freeing; each count decremented and pages with count 0 released.

## KTimeableInterruptEvent

`class KTimeableInterruptEvent extends KSynchronizationInterruptEvent` Size `0x10` bytes. Abstract base for KThread, KTimer, and the dummy subclass at offset `0x10` of KTimerAndWDTManager; instances tracked by KTimerAndWDTManager. As of 11.3.0-36 a second virtual method decides whether to remove an object from the tracked list.

| Offset | Type | Description |
|---|---|---|
| `0x0` | void** | Pointer to vtable |
| `0x4` | KSynchronizationInterruptEvent* | Next interrupt event; linked list can contain cycles. For KThread instances usually a KTimer, and vice-versa |
| `0x8` | s64 | Desired time point (relative to CPU power-on) in CPU ticks for KTimerAndWDTManager |

## KSchedulableInterruptEvent

`class KSchedulableInterruptEvent extends KSynchronizationInterruptEvent` Size `0x8` bytes. Abstract base for KScheduler, KFIQInterruptEvent, KUserBindableInterruptEvent, KThread, etc. The virtual interrupt function returns an instance to this (as KSchedulableInterruptEvent); after being added to the current core's KSchedulableInterruptEventLinkedList and picked up by its kernel thread, the second virtual function executes; subclasses that also inherit KSynchronizationObject are signaled as well.

| Offset | Type | Description |
|---|---|---|
| `0x0` | void** | Pointer to vtable |
| `0x4` | KSynchronizationInterruptEvent* | Next interrupt event, usually KSchedulableInterruptEvent; linked list can contain cycles |

## KSharedMemory

`class KSharedMemory extends KAutoObject and KLinkedList;` Size `0x28` bytes.

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Pointer to vtable |
| `0x4` | u32 | Reference count |
| `0x8` | u32 | Node count for KBlockInfo objects |
| `0xC` | KLinkedListNode* | First node in list of KBlockInfo objects for this KSharedMemory |
| `0x10` | KLinkedListNode* | Last node in that list |
| `0x14` | KProcess* | Owner |
| `0x18` | u32 | Owner permissions |
| `0x1C` | u32 | Other processes' permissions for this block |
| `0x20` | u8 | Set after KBlockInfo is generated for the KSharedMemory |
| `0x21` | s8 | Set after all KBlockInfo is generated |
| `0x22` | u8 | Unknown |
| `0x24` | u32 | Address |

## KThreadLocalPage

Size `0x18` bytes: `0x0` u32 pointer to memory page used for thread local regions of threads owned by a process; `0x4` KProcess* owner process; `0x8` u32 number of threads owned by the process; `0xC` char[8] usage tracking; `0x14` u32 zero.

Tracking array: each char is 1 or 0, one char per thread local region; `0x200` bytes/region × 8 regions = `0x1000` bytes = 1 page. Chars set to 1 = region unused, 0 = in use. Processes with more than 8 threads have multiple KThreadLocalPages linked with KLinkedListNodes.

## KMutex

`class KMutex extends KSynchronizationObject;` Size `0x2C` bytes. Inherits sync header, but `0x8` is described as node count for threads.

| Offset | Type | Description |
|---|---|---|
| `0x8` | u32 | Node count for threads |
| `0xC` | KLinkedListNode* | First node of threads syncing with this object |
| `0x10` | KLinkedListNode* | Last node of threads syncing with this object |
| `0x14` | KMutexLinkedListNode | Previous and next mutexes |
| `0x1C` | u32 | Threads using this mutex |
| `0x20` | KThread* | Thread that has the KMutex locked |
| `0x24` | u32 | Priority |
| `0x28` | KProcess* | Owner |

Declarations: `struct KMutexLinkedList { KMutex *first, *last; };` and `struct KMutexLinkedListNode { KMutex *prev, *next; };`

## KEvent

`class KEvent extends KSynchronizationObject and KUserBindableInterruptEvent;` Size `0x28` bytes. Inherits sync header `0x0`–`0x10`.

| Offset | Type | Description |
|---|---|---|
| `0x14` | KUserBindableInterruptEvent | Interrupt event (*this) |
| `0x20` | bool | Event is signaled |
| `0x21` | bool | Manual clear |
| `0x22` | u8 | Reset type |
| `0x23` | u8 | Unused, alignment |
| `0x24` | KProcess* | Owner |

## KSchedulableInterruptEventLinkedList

Size `0x10` bytes; exactly one instance per core. When a KSchedulableInterruptEvent's interrupt handler returns anything other than NULL or 1, it is added to this list. The handling thread (created by the kernel main function) is then scheduled and context-switched; it pops the first interrupt event, executes its second virtual function, then unschedules itself and switches context back.

| Offset | Type | Description |
|---|---|---|
| `0x0` | KSchedulableInterruptEvent* | First interrupt event |
| `0x4` | KSchedulableInterruptEvent* | Last interrupt event |
| `0x8` | u32 | Unused |
| `0xC` | KThread* const | Kernel thread of priority 0 handling this object |

## KTLBOperationsInterruptEvent

`class KTLBOperationsInterruptEvent extends KBaseInterruptEvent` One instance per core. Size `0x10` bytes.

| Offset | Type | Description |
|---|---|---|
| `0x0` | void** | Pointer to vtable |
| `0x4` | KProcessHwInfo* | Context info (for operation 1) |
| `0x8` | void* | Virtual address (for operation 2) |
| `0xC` | u32 | Current operation |

Operations (any other value → kernel panic): 0 = no operation (set by the interrupt handler on completion); 1 = invalidate unified TLB entries on context ID match; 2 = invalidate entire unified TLB; 3 = invalidate unified TLB entries on VA match; 4 = reset context (context ID to 0, TTB0 to <end of userland memory>).

## KServerSession

`class KServerSession extends KSynchronizationObject;` Size `0x24` bytes. Inherits sync header `0x0`–`0x10`.

| Offset | Type | Description |
|---|---|---|
| `0x14` | KSession* | Pointer to parent session |
| `0x18` | KThread* | Last stolen KThread during sync request — current thread when KServerSession code runs during svc; noted in `KThread+0xA8` too |
| `0x1C` | KThread* | First stolen KThread during sync request |
| `0x20` | KThread* | KThread that originated the session |

## KServerPort

`class KServerPort extends KSynchronizationObject;` Size `0x24` bytes. Inherits sync header `0x0`–`0x10`.

| Offset | Type | Description |
|---|---|---|
| `0x14` | u32 | Node count for threads |
| `0x18` | KLinkedListNode* | First node of KServerSessions associated with this object |
| `0x1C` | KLinkedListNode* | Last node of KServerSessions associated with this object |
| `0x20` | KPort* | Pointer to parent KPort |

## KSemaphore

`class KSemaphore extends KSynchronizationObject and KUserBindableInterruptEvent;` Size `0x2C` bytes. Inherits sync header `0x0`–`0x10`.

| Offset | Type | Description |
|---|---|---|
| `0x14` | KUserBindableInterruptEvent | Interrupt event (*this) |
| `0x20` | u32 | Count |
| `0x24` | u32 | Max count |
| `0x28` | KProcess* | Owner |

## KBaseInterruptEvent

Abstract base class for all interrupt events. Size `0x4` bytes: `0x0` void** vtable.

Defines virtual `KSchedulableInterruptEvent* handleInterruptAndGetKSchedulableInterruptEvent(u32 interruptID) = 0` — the function called by the IRQ handler, returning a KSchedulableInterruptEvent whose second virtual method (signaling the object) is called after a reschedule. If NULL or 1 is returned nothing is signaled; if NULL, no post-interrupt rescheduling is done. The kernel uses the KEventInterruptEvent field of a KEvent when binding public interrupts per `svcBindInterrupt`.

## KDebugThread

Size `0x18` bytes.

| Offset | Type | Description |
|---|---|---|
| `0x0` | KThread* | KThread this KDebugThread is linked to |
| `0x4` | u8 | `svcBreak` used with type != (UN)LOAD_RO |
| `0x5` | u8 | Thread locked by KDebug-related functions |
| `0x6` | u8 | Thread shall be locked, set by KDebug-related functions |
| `0x7` | u8 | SCHEDULE IN/OUT debug events: 0 = IN, 1 = OUT |
| `0x8` | u8 | Thread is attached |
| `0x9` | u8 | SYSCALL IN/OUT debug events: 0 = IN, 1 = OUT |
| `0xA` | u8[2] | Padding |
| `0xC` | u32 | Thread exit reason |
| `0x10` | u32 | ID of the creator thread |
| `0x14` | u32 | Fault Address Register (when applicable) |

## KClientSession

`class KClientSession extends KSynchronizationObject;` Size `0x20` bytes.

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Pointer to vtable |
| `0x4` | u32 | Reference count |
| `0x8` | u32 | KLinkedListNode count for object |
| `0xC` | KLinkedListNode* | First node of KThreads using this client session |
| `0x10` | KLinkedListNode* | Last node of KThreads using this client session |
| `0x14` | KSession* | Pointer to parent session |
| `0x18` | u32 | Session status (1 = open; 2 = closed by client; 3 = closed by server?) |
| `0x1C` | KClientPort* | Associated client port inside parent KPort |

## KDmaObject

`class KDmaObject extends KSynchronizationObject;` Size `0x18` bytes. Inherits sync header `0x0`–`0x10`.

| Offset | Type | Description |
|---|---|---|
| `0x14` | u8 | Configuration number, initialized to `0xFF`(-1) |
| `0x15` | u8 | Dma started, initialized to 1 |
| `0x16` | u16 | Unused |

## KClientPort

`class KClientPort extends KSynchronizationObject;` Size `0x1C` bytes. Inherits sync header `0x0`–`0x10`.

| Offset | Type | Description |
|---|---|---|
| `0x14` | s16 | Current connection count to port |
| `0x16` | s16 | Max connection count to port |
| `0x18` | KPort* | Pointer to the parent port object |

## KSynchronizationInterruptEvent

`class KSynchronizationInterruptEvent extends KBaseInterruptEvent` Size `0x8` bytes. Abstract base for interrupt events of synchronization objects: KSchedulableInterruptEvent, KTimeableInterruptEvent, KSendableInterruptEvent. No new virtual function defined.

| Offset | Type | Description |
|---|---|---|
| `0x0` | void** | Pointer to vtable |
| `0x4` | KSynchronizationInterruptEvent* | Next interrupt event; linked list can contain cycles |

## KRecursiveLock

Size `0x8` bytes; used for critical sections etc. Three methods: Lock, Unlock, LocalUnlock — the last two differ only in that LocalUnlock never triggers SGI #8 (rescheduling signal, associated with KScheduler objects). Lock/Unlock blocks always use the same object; Lock/LocalUnlock always use the associated attribute of the timer/watchdog timer interrupt object.

| Offset | Type | Description |
|---|---|---|
| `0x0` | KThread* | Thread owning the lock |
| `0x4` | s32 | Lock count |

## KSynchronizationObject

`class KSynchronizationObject extends KAutoObject;` Size `0x14` bytes — see Common inherited headers: `0x0` vtable, `0x4` refcount, `0x8` sync-thread count, `0xC` first sync-thread node, `0x10` last sync-thread node.

## KObjectMutex

Size `0x8` bytes. Provides thread-safety when manipulating kernel objects such as KProcessHwInfo, KProcessHandleTable, InterruptTable, etc.

| Offset | Type | Description |
|---|---|---|
| `0x0` | KThread* | Thread owning the mutex |
| `0x4` | s16 | Incremented at start of each "try-acquire" loop, then decremented; error detection (error if counter > 0) |
| `0x6` | s16 | Incremented before each context switch while trying to acquire, then decremented |

## KObjectList

Size `0x28` bytes.

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Current count for object |
| `0x4` | KLinkedListNode* | Node for first object in list |
| `0x8` | KLinkedListNode* | Node for last object in list |
| `0xC` | KObjectMutex | Mutex |
| `0x14` | u16 | Total objects of this type created |
| `0x16` | u16 | Alignment |
| `0x18` | KObjectLink | Object info tracking |

## KSendableInterruptEvent

`class KSendableInterruptEvent extends KSynchronizationInterruptEvent;` Size `0x8` bytes. Abstract base for KProcess, KThread and some DMA-related objects; used with KInterruptEventMailbox.

| Offset | Type | Description |
|---|---|---|
| `0x0` | void** | Pointer to vtable |
| `0x4` | KSynchronizationInterruptEvent* | Next interrupt event, of type KSendableInterruptEvent |

## KAutoObject

Reference-counted object that destroys itself when no references remain. Size `0x8` bytes: `0x0` u32 vtable; `0x4` u32 reference count (`u32 m_referenceCount; // 0x4`, protected virtual destructor `~KAutoObject() { }`).

## KMemoryBlock

Size `0x14` bytes.

| Offset | Type | Description |
|---|---|---|
| `0x0` | void* | Base address of memory block |
| `0x4` | u32 | Block size in pages |
| `0x8` | u32 | Memory block permissions — rwx |
| `0xC` | u32 | Memory state bitflags — lowest byte = memory type, second byte = specific block properties |
| `0x10` | u32 | Zero |

## KObjectLink

Size `0x10` bytes; keeps track of kernel objects and allocates new ones.

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Pointer to next available kernel object |
| `0x4` | u32 | Pointer to first kernel object |
| `0x8` | u32 | Size of kernel heap allocation for this kernel object |
| `0xC` | u32 | Size of this kernel object |

## KLinkedList

Size `0xC` bytes: `0x0` u32 KLinkedListNode count; `0x4` KLinkedListNodePair — KLinkedListNode* pointer to first node in the list of objects, KLinkedListNode* pointer to last node in the list of objects.

## KAddressArbiter

`class KAddressArbiter extends KAutoObject;` Size `0x14` bytes.

| Offset | Type | Description |
|---|---|---|
| `0x8` | KThread* | Last |
| `0xC` | KThread* | First |
| `0x10` | KProcess* | Process |

## KLinkedListNode

Size `0xC` bytes: `0x0` KLinkedListNode* next; `0x4` KLinkedListNode* previous; `0x8` void* pointer to the node's data ('key' field).

## KObjectName

Size `0x10` bytes: `0x0` char[12] object name; `0xC` KClientPort* — KClientPort that's part of the parent KPort that uses this module.

## KInterruptEvent

Redirect: see KSynchronizationInterruptEvent.

## KHeapChunkHeader

Redirect: see MemoryBlockHeader.

## KHeapHeader

Redirect: see KHeapChunkHeader.