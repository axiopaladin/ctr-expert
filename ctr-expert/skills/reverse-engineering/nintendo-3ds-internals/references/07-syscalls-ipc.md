# 3DS Syscalls, Kernel ABI and IPC

Notes compiled from 3dbrew wiki pages (SVC, IPC, Error codes, Services API, Mysteries, Kernel ABI, Titles With Code Symbols, IPCCommandExample2, IPCCommandExample, and redirect pages). Hex values are preserved exactly as in the source.

## SVC

Note: The argument-lists here apply to the official syscall wrapper-functions that are found in userland processes. The actual ordering passed to the kernel via the SVC instruction is documented in Kernel ABI.

NF: NATIVE_FIRM. TF: TWL_FIRM.

### SVC syscall table

| Id | NF ARM11 | NF ARM9 | TF ARM11 | Signature | Notes |
|---|---|---|---|---|---|
| `0x01` | Yes | No | No | Result ControlMemory(u32* outaddr, u32 addr0, u32 addr1, u32 size, MemoryOperation operation, MemoryPermission permissions) | Outaddr is usually the same as the input addr0. |
| `0x02` | Yes | No | No | Result QueryMemory(MemoryInfo* info, PageInfo* out, u32 Addr) |  |
| `0x03` | Yes | No | No | void ExitProcess(void) |  |
| `0x04` | Yes | No | No | Result GetProcessAffinityMask(u8* affinitymask, Handle process, s32 processorcount) |  |
| `0x05` | Yes | No | No | Result SetProcessAffinityMask(Handle process, u8* affinitymask, s32 processorcount) |  |
| `0x06` | Yes | No | No | Result GetProcessIdealProcessor(s32 *idealprocessor, Handle process) |  |
| `0x07` | Yes | No | No | Result SetProcessIdealProcessor(Handle process, s32 idealprocessor) |  |
| `0x08` | Yes | Yes | Yes | Result CreateThread(Handle* thread, func entrypoint, u32 arg, u32 stacktop, s32 threadpriority, s32 processorid) |  |
| `0x09` | Yes | Yes | Yes | void ExitThread(void) |  |
| `0x0A` | Yes | Yes | Yes | void SleepThread(s64 nanoseconds) |  |
| `0x0B` | Yes | Yes | Yes | Result GetThreadPriority(s32* priority, Handle thread) |  |
| `0x0C` | Yes | Yes | Yes | Result SetThreadPriority(Handle thread, s32 priority) |  |
| `0x0D` | Yes | No | No | Result GetThreadAffinityMask(u8* affinitymask, Handle thread, s32 processorcount) |  |
| `0x0E` | Yes | No | No | Result SetThreadAffinityMask(Handle thread, u8* affinitymask, s32 processorcount) | Replaced with a stub in ARM11 NATIVE_FIRM kernel beginning with 8.0.0-18. |
| `0x0F` | Yes | No | No | Result GetThreadIdealProcessor(s32* processorid, Handle thread) |  |
| `0x10` | Yes | No | No | Result SetThreadIdealProcessor(Handle thread, s32 processorid) | Replaced with a stub in ARM11 NATIVE_FIRM kernel beginning with 8.0.0-18. |
| `0x11` | Yes | No | No | s32 GetCurrentProcessorNumber(void) |  |
| `0x12` | Yes | No | No | Result Run(Handle process, StartupInfo* info) | This starts the main() thread. Buf+0 is main-thread priority, Buf+4 is main-thread stack-size. |
| `0x13` | Yes | Yes | Yes | Result CreateMutex(Handle* mutex, bool initialLocked) |  |
| `0x14` | Yes | Yes | Yes | Result ReleaseMutex(Handle mutex) |  |
| `0x15` | Yes | Yes | Yes | Result CreateSemaphore(Handle* semaphore, s32 initialCount, s32 maxCount) |  |
| `0x16` | Yes | Yes | Yes | Result ReleaseSemaphore(s32* count, Handle semaphore, s32 releaseCount) |  |
| `0x17` | Yes | Yes | Yes | Result CreateEvent(Handle* event, ResetType resettype) |  |
| `0x18` | Yes | Yes | Yes | Result SignalEvent(Handle event) |  |
| `0x19` | Yes | Yes | Yes | Result ClearEvent(Handle event) |  |
| `0x1A` | Yes | Yes | Yes | Result CreateTimer(Handle* timer, ResetType resettype) |  |
| `0x1B` | Yes | Yes | Yes | Result SetTimer(Handle timer, s64 initial_nanoseconds, s64 interval) |  |
| `0x1C` | Yes | Yes | Yes | Result CancelTimer(Handle timer) |  |
| `0x1D` | Yes | Yes | Yes | Result ClearTimer(Handle timer) |  |
| `0x1E` | Yes | No | No | Result CreateMemoryBlock(Handle* memblock, u32 addr, u32 size, MemoryPermission mypermission, MemoryPermission otherpermission) |  |
| `0x1F` | Yes | No | No | Result MapMemoryBlock(Handle memblock, u32 addr, MemoryPermission mypermissions, MemoryPermission otherpermission) |  |
| `0x20` | Yes | No | No | Result UnmapMemoryBlock(Handle memblock, u32 addr) |  |
| `0x21` | Yes | Yes | Yes | Result CreateAddressArbiter(Handle* arbiter) |  |
| `0x22` | Yes | Yes | Yes | Result ArbitrateAddress(Handle arbiter, u32 addr, ArbitrationType type, s32 value, s64 nanoseconds) |  |
| `0x23` | Yes | Yes | Yes | Result CloseHandle(Handle handle) |  |
| `0x24` | Yes | Yes | Yes | Result WaitSynchronization1(Handle handle, s64 timeout_nanoseconds) |  |
| `0x25` | Yes | Yes | Yes | Result WaitSynchronizationN(s32* out, Handle* handles, s32 handlecount, bool waitAll, s64 timeout_nanoseconds) |  |
| `0x26` | Yes | No | No | Result SignalAndWait(s32* out, Handle signal, Handle* handles, s32 handleCount, bool waitAll, s64 nanoseconds) | Stubbed |
| `0x27` | Yes | Yes | Yes | Result DuplicateHandle(Handle* out, Handle original) |  |
| `0x28` | Yes | Yes | Yes | s64 GetSystemTick(void) (This returns the total CPU ticks elapsed since the CPU was powered-on) |  |
| `0x29` | Yes | No | No | Result GetHandleInfo(s64* out, Handle handle, HandleInfoType type) |  |
| `0x2A` | Yes | Yes | Yes | Result GetSystemInfo(s64* out, SystemInfoType type, s32 param) |  |
| `0x2B` | Yes | Yes | Yes | Result GetProcessInfo(s64* out, Handle process, ProcessInfoType type) |  |
| `0x2C` | Yes | Yes | Yes | Result GetThreadInfo(s64* out, Handle thread, ThreadInfoType type) |  |
| `0x2D` | Yes | No | No | Result ConnectToPort(Handle* out, const char* portName) |  |
| `0x2E` | Yes | No | No | Result SendSyncRequest1(Handle session) | Stubbed |
| `0x2F` | Yes | No | No | Result SendSyncRequest2(Handle session) | Stubbed |
| `0x30` | Yes | No | No | Result SendSyncRequest3(Handle session) | Stubbed |
| `0x31` | Yes | No | No | Result SendSyncRequest4(Handle session) | Stubbed |
| `0x32` | Yes | No | No | Result SendSyncRequest(Handle session) |  |
| `0x33` | Yes | No | No | Result OpenProcess(Handle* process, u32 processId) |  |
| `0x34` | Yes | No | No | Result OpenThread(Handle* thread, Handle process, u32 threadId) |  |
| `0x35` | Yes | No | Yes | Result GetProcessId(u32* processId, Handle process) |  |
| `0x36` | Yes | No | No | Result GetProcessIdOfThread(u32* processId, Handle thread) |  |
| `0x37` | Yes | Yes | Yes | Result GetThreadId(u32* threadId, Handle thread) |  |
| `0x38` | Yes | No | No | Result GetResourceLimit(Handle* resourceLimit, Handle process) |  |
| `0x39` | Yes | No | No | Result GetResourceLimitLimitValues(s64* values, Handle resourceLimit, LimitableResource* names, s32 nameCount) |  |
| `0x3A` | Yes | No | No | Result GetResourceLimitCurrentValues(s64* values, Handle resourceLimit, LimitableResource* names, s32 nameCount) |  |
| `0x3B` | Yes | No | No | Result GetThreadContext(ThreadContext* context, Handle thread) | Stubbed |
| `0x3C` | Yes | Yes | Yes | Break(BreakReason reason) / Break(BreakReason debugReason, const void* croInfo, u32 croInfoSize) |  |
| `0x3D` | Yes | Yes | Yes | OutputDebugString(void const, int) | Does nothing on non-debug units. |
| `0x3E` | Yes | No | No | ControlPerformanceCounter(unsigned long long, int, unsigned int, unsigned long long) |  |
| `0x47` | Yes | No | No | Result CreatePort(Handle* portServer, Handle* portClient, const char* name, s16 maxSessions) | Setting name=NULL creates a private port not accessible from svcConnectToPort. |
| `0x48` | Yes | No | No | Result CreateSessionToPort(Handle* session, Handle port) |  |
| `0x49` | Yes | No | No | Result CreateSession(Handle* sessionServer, Handle* sessionClient) |  |
| `0x4A` | Yes | No | No | Result AcceptSession(Handle* session, Handle port) |  |
| `0x4B` | Yes | No | No | Result ReplyAndReceive1(s32* index, Handle* handles, s32 handleCount, Handle replyTarget) | Stubbed. |
| `0x4C` | Yes | No | No | Result ReplyAndReceive2(s32* index, Handle* handles, s32 handleCount, Handle replyTarget) | Stubbed. |
| `0x4D` | Yes | No | No | Result ReplyAndReceive3(s32* index, Handle* handles, s32 handleCount, Handle replyTarget) | Stubbed. |
| `0x4E` | Yes | No | No | Result ReplyAndReceive4(s32* index, Handle* handles, s32 handleCount, Handle replyTarget) | Stubbed. |
| `0x4F` | Yes | No | No | Result ReplyAndReceive(s32* index, Handle* handles, s32 handleCount, Handle replyTarget) |  |
| `0x50` | Yes | Yes | Yes | Result BindInterrupt(Interrupt name, Handle eventOrSemaphore, s32 priority, bool isLevelHighActive) |  |
| `0x51` | Yes | Yes | Yes | Result UnbindInterrupt(Interrupt name, Handle eventOrSemaphore) |  |
| `0x52` | Yes | Yes | Yes | Result InvalidateProcessDataCache(Handle process, void* addr, u32 size) |  |
| `0x53` | Yes | Yes | Yes | Result StoreProcessDataCache(Handle process, void const* addr, u32 size) |  |
| `0x54` | Yes | Yes | Yes | Result FlushProcessDataCache(Handle process, void const* addr, u32 size) |  |
| `0x55` | Yes | Yes | Yes | Result StartInterProcessDma(Handle* dma, Handle dstProcess, void* dst, Handle srcProcess, const void* src, u32 size, const DmaConfig* config) |  |
| `0x56` | Yes | Yes | Yes | Result StopDma(Handle dma) |  |
| `0x57` | Yes | Yes | Yes | Result GetDmaState(DmaState* state, Handle dma) |  |
| `0x58` | Yes | Yes | Yes | RestartDma(Handle, void *, void const*, unsigned int, signed char) |  |
| `0x59` | Yes | No? | No | SetGpuProt(s8 input_flag). Implemented with 11.3.0-X, see below. |  |
| `0x5A` | Yes | No? | No | SetWifiEnabled(s0 input_flag). Implemented with 11.4.0-X, see below. |  |
| `0x60` | Yes | No | No | Result DebugActiveProcess(Handle* debug, u32 processID) |  |
| `0x61` | Yes | No | No | Result BreakDebugProcess(Handle debug) |  |
| `0x62` | Yes | No | No | Result TerminateDebugProcess(Handle debug) |  |
| `0x63` | Yes | No | No | Result GetProcessDebugEvent(DebugEventInfo* info, Handle debug) |  |
| `0x64` | Yes | No | No | Result ContinueDebugEvent(Handle debug, u32 flags) |  |
| `0x65` | Yes | No | No | Result GetProcessList(s32* processCount, u32* processIds, s32 processIdMaxCount) |  |
| `0x66` | Yes | No | No | Result GetThreadList(s32* threadCount, u32* threadIds, s32 threadIdMaxCount, Handle domain) |  |
| `0x67` | Yes | No | No | Result GetDebugThreadContext(ThreadContext* context, Handle debug, u32 threadId, u32 controlFlags) |  |
| `0x68` | Yes | No | No | Result SetDebugThreadContext(Handle debug, u32 threadId, const ThreadContext* context, u32 controlFlags) |  |
| `0x69` | Yes | No | No | Result QueryDebugProcessMemory(MemoryInfo* blockInfo, PageInfo* pageInfo, Handle debug, u32 addr) |  |
| `0x6A` | Yes | No | No | Result ReadProcessMemory(void* buffer, Handle debug, u32 addr, u32 size) |  |
| `0x6B` | Yes | No | No | Result WriteProcessMemory(Handle debug, void const* buffer, u32 addr, u32 size) |  |
| `0x6C` | Yes | No | No | Result SetHardwareBreakPoint(s32 registerId, u32 control, u32 value) |  |
| `0x6D` | Yes | No | No | GetDebugThreadParam(s64* unused, u32* out, Handle kdebug, u32 threadId, DebugThreadParameter param) |  |
| `0x70` | Yes | No | No | Result ControlProcessMemory(Handle KProcess, unsigned int Addr0, unsigned int Addr1, unsigned int Size, unsigned int Type, unsigned int Permissions) |  |
| `0x71` | Yes | No | No | Result MapProcessMemory(Handle process, u32 startAddr, u32 size) |  |
| `0x72` | Yes | No | No | Result UnmapProcessMemory(Handle process, u32 startAddr, u32 size) |  |
| `0x73` | Yes | No | No | Result CreateCodeSet(Handle* handle_out, struct CodeSetInfo, u32 code_ptr, u32 ro_ptr, u32 data_ptr) |  |
| `0x74` | Yes | No | No | Result RandomStub() | Stubbed |
| `0x75` | Yes | No | No | Result CreateProcess(Handle* handle_out, Handle codeset_handle, u32 arm11kernelcaps_ptr, u32 arm11kernelcaps_num) |  |
| `0x76` | Yes | No | No | TerminateProcess(Handle) |  |
| `0x77` | Yes | No | No | Result SetProcessResourceLimits(Handle KProcess, Handle KResourceLimit) |  |
| `0x78` | Yes | No | No | Result CreateResourceLimit(Handle *KResourceLimit) |  |
| `0x79` | Yes | No | No | Result SetResourceLimitLimitValues(Handle res_limit, LimitableResource* resource_type_list, s64* resource_list, u32 count) |  |
| `0x7A` | Yes | No | Yes | AddCodeSegment (unsigned int Addr, unsigned int Size) | Stubbed on NATIVE_FIRM beginning with 2.0.0-2. Used during TWL_FIRM boot. |
| `0x7B` | Yes | Yes | No | Backdoor(unsigned int CodeAddress) | This is used on ARM9 NATIVE_FIRM. No ARM11 processes have access to it without some form of kernelhax, and this was removed on 11.0.0-33 (for ARM11). |
| `0x7C` | Yes | Yes | Yes | KernelSetState(unsigned int Type, ...) | The type determines the args to be passed |
| `0x7D` | Yes | No | No | Result QueryProcessMemory(MemInfo *Info, unsigned int *Out, Handle KProcess, unsigned int Addr) |  |
| `0xFF` | Yes | Yes | Yes | Stop point | The svcaccesscontrol mask doesn't apply for this SVC. This svc doesn't check the "debug mode enabled" flag either. Does nothing if there is no KDebug object associated to the current process. Stubbed on ARM9 NATIVE_FIRM. |

Note that "stubbed" here means that the SVC only returns an error, as in the following snippet:

```
ROM:FFF04D98                 LDR             R0, =0xF8C007F4
ROM:FFF04D9C                 BX              LR
```

### Types and structures

#### enum ResetType

| Reset type | Id |
|---|---|
| ONESHOT | 0 |
| STICKY | 1 |
| PULSE | 2 |

Timers/Events may be waited on by a thread using svcWaitSynchronization. Once the timer runs out/the event gets signaled, threads waiting on the respective handles until the timer/event is reset. STICKY timers/events wake up threads until they are explicitly reset by some thread. ONESHOT timers/events will wake up exactly one thread and then are reset automatically. PULSE timers will be reset after waking up one thread too, but will also be started again immediately. It's unknown whether PULSE is a valid reset type for events.

#### struct StartupInfo

| Type | Field |
|---|---|
| s32 | Priority |
| u32 | Stack size |
| s32 | argc |
| s16* | argv |
| s16* | envp |

#### enum BreakReason

| Break Reason | Value |
|---|---|
| PANIC | 0 |
| ASSERT | 1 |
| USER | 2 |

#### struct DebugEventInfo

Size: `0x28` bytes

When using svcGetProcessDebugEvent, the kernel fetches the first KEventInfo instance of the process's KDebug. The debug event is handled and parsed into this structure.

| Type | Field |
|---|---|
| u32 | Event type |
| u32 | Thread ID (not used in all events) |
| u32 | Flags. Bit0 means that svcContinueDebugEvent needs to be called for this event |
| u8[4] | Remnants of the corresponding flags in KEventInfo, always 0 here |
| u32[6] | Event-specific data (see below) |

| Event type | Id |
|---|---|
| ATTACH PROCESS | 0 |
| ATTACH THREAD | 1 |
| EXIT THREAD | 2 |
| EXIT PROCESS (1) | 3 |
| EXCEPTION | 4 |
| DLL LOAD (3) | 5 |
| DLL UNLOAD (3) | 6 |
| SCHEDULE IN (1) (2) | 7 |
| SCHEDULE OUT (1) (2) | 8 |
| SYSCALL IN (1) (2) | 9 |
| SYSCALL OUT (1) (2) | 10 |
| OUTPUT STRING | 11 |
| MAP (1) (2) | 12 |

(1) Non-blocking: all other events preempt and block all the threads of their process until they are continued.

(2) There is handling code in the kernel but nothing signal those events.

(3) Completely removed from the kernel, but referenced in DMNT. Stubbed relocation code (e.g., in Process9 and in PXI sysmodule) and even whole libraries (e.g., in PXI sysmodule's .rodata section) seem to indicate that Nintendo used dynamic libraries early in system development.

When calling svcDebugActiveProcess, an ATTACH PROCESS debug event is signaled, then ATTACH THREAD for each of its opened threads, then finally ATTACH BREAK.

ATTACH THREAD events are also emitted when a thread is created from an attached process.

##### ATTACH PROCESS event

| Type | Field |
|---|---|
| u64 | Program ID |
| char[8] | Process name |
| u32 | Process ID |
| u32 | "Other" flag. Always 0 in available kernel versions |

##### ATTACH THREAD event

| Type | Field |
|---|---|
| u32 | Creator thread ID (0 if attached by svcDebugActiveProcess) |
| void * | Thread local storage |
| u32 * | Entrypoint = .text load address of the parent process |

##### EXIT THREAD/PROCESS events

A single u32 reason field is used.

Thread exit reasons:

| Reason | Id |
|---|---|
| (None) | 0 |
| TERMINATE | 1 |
| EXIT PROCESS | 2 |
| TERMINATE PROCESS | 3 |

Process exit reasons:

| Reason | Id |
|---|---|
| (None) | 0 |
| TERMINATE | 1 |
| DEBUG TERMINATE | 2 |

##### EXCEPTION event

| Type | Field |
|---|---|
| u32 | Exception type |
| u32 | Exception address |
| u32[4] | Type-specific data, see below |

Exception types:

| Exception type | Id |
|---|---|
| UNDEFINED INSTRUCTION | 0 |
| PREFETCH ABORT | 1 |
| DATA ABORT | 2 |
| UNALIGNED DATA ACCESS | 3 |
| ATTACH BREAK | 4 |
| STOP POINT | 5 |
| USER BREAK | 6 |
| DEBUGGER BREAK | 7 |
| UNDEFINED SYSCALL | 8 |

UNDEFINED INSTRUCTION/PREFETCH ABORT/DATA ABORT/UNALIGNED DATA ACCESS/UNDEFINED SYSCALL events:

| Type | Field |
|---|---|
| u32 | Fault information: Fault Address Register (for DATA ABORT and UNALIGNED DATA ACCESS), attempted SVC ID (for UNDEFINED SYSCALL), otherwise 0 |

STOP POINT event:

| Type | Field |
|---|---|
| u32 | Stop point type that caused the event: 0 = svc 0xFF, 1 = breakpoint, 2 = watchpoint |
| u32 | Fault information: FAR for watchpoints, 0 otherwise |

USER BREAK event:

| Type | Field |
|---|---|
| u32 | Break reason |
| u32[2] | Info for LOAD_RO and UNLOAD_RO |

User break types:

| Reason | Id |
|---|---|
| PANIC | 0 |
| ASSERT | 1 |
| USER | 2 |
| LOAD_RO | 3 |
| UNLOAD_RO | 4 |

DEBUGGER BREAK event:

| Type | Field |
|---|---|
| s32[4] | IDs of the attached process's threads that were running on each core at the time of the svcBreakDebugProcess call, or -1 (only the first 2 values are meaningful on O3DS). |

SCHEDULE/SYSCALL IN/OUT events:

| Type | Field |
|---|---|
| u64 | Clock tick |
| u32 | CPU ID (SCHEDULE events) Syscall (SYSCALL events) |

OUTPUT STRING event:

| Type | Field |
|---|---|
| u32 | String address |
| u32 | String size |

MAP event:

| Type | Field |
|---|---|
| u32 | Mapped address |
| u32 | Mapped size |
| u32 | MemoryPermission |
| u32 | MemoryState |

#### struct ThreadContext

Size: `0xCC` bytes

| Offset | Type | Description |
|---|---|---|
| 0x0 | CpuRegisters | Saved CPU registers (r0-r12, sp, lr, pc, cpsr) |
| 0x44 | FpuRegisters | Saved FPU registers (d0-d15, fpscr, fpexc) |

The user needs to adjust pc for exceptions that occured while in Thumb mode.

Flags for svcGetDebugThreadContext/svcSetDebugThreadContext:

| Bit | Description |
|---|---|
| 0 | Get/set CPU GPRs (r0-r12) |
| 1 | Get/set CPU SPRs (sp, lr, pc, cpsr) |
| 2 | Get/set FPU GPRs (d0-d15 aka. f0-f31) |
| 3 | Get/set FPU SPRs (fpscr, fpexc) |

When setting CPSR, the following assignment is done: `ctx->cpsr = ctx->cpsr & 0x7F0FDFF | userCtx->cpuRegisters.cpsr & 0xF80F0200;`. This is to avoid obvious security issues.

#### enum DebugThreadParameter

| Parameter | Id |
|---|---|
| PRIORITY | 0 |
| SCHEDULING_MASK_LOW | 1 |
| CPU_IDEAL | 2 |
| CPU_CREATOR | 3 |

#### typedef Handle

User-visible references to internal objects are represented by 32-bit integers called handles. Handles are only valid in the process they have been created in; hence, they cannot be exchanged between processes directly (the IPC functions provide a mean to copy handles to other processes, though).

There are a number of special-purpose handles, which provide easy access to information on objects in the current process:

| Handle | Description |
|---|---|
| `0xFFFF8000` | Handle to the active thread |
| `0xFFFF8001` | Handle to the active process |

#### svcSetHardwareBreakPoint

This is essentially an interface for writing values to the debug-unit (B/W)RP registers. registerId range 0..5 = breakpoints(BRP0-5), `0x100`..`0x101` = watchpoints(WRP0-1), anything outside of these ranges will result in an error. This is used for both adding and removing/disabling breakpoints/watchpoints, hence the raw control value parameter.

Here the kernel sets bit15 in the DSCR, to enable monitor-mode debugging.

Regardless of whether this is for a BRP, when bit21 is set in the control input parameter(BRP type = contextID), the kernel will load the target process contextID and use that internally for the value field. The target process is specified via a KDebug handle passed as the "value" parameter.

Lastly, the kernel disables the specified (B/W)RP, then writes the value parameter / loaded contextID to the (B/W)VR, then writes the input control value to the (B/W)CR.

#### DMA

The CTRSDK code for using svcStartInterProcessDma will execute svcBreak when svcStartInterProcessDma returns an error(except for certain error value(s)). Therefore on retail, triggering a svcStartInterProcessDma via a system-module which results in an error from svcStartInterProcessDma will result in the system-module terminating.

#### Interrupt Handling

svcBindInterrupt registers the given event or semaphore corresponding to the handle to the global "interrupt table" for the given interrupt ID. Interrupts 0-14 and 16-31 can never be mapped regardless of the interrupt flags of the process's exheader, and the latter are not checked when mapping interrupt 15. The "is level high active"/"is manual clear" parameter must be false when binding a semaphore handle (otherwise `0xD8E007EE` "invalid combination" is returned).

If something was already registered for the given ID, svcBindInterrupt returns error `0xD8E007F0`. See KBaseInterruptEvent for more information on what happens on receipt of an interrupt.

Applications hence can wait for specific interrupts to happen by calling WaitSynchronization(N) on the event or semaphore handles.

The set of existing ARM11 interrupts is listed on this page (of the source wiki).

#### Debugging

DebugActiveProcess is used to attach to a process for debugging. This SVC can only be used when the target process' ARM11 descriptors stored in the exheader have the kernel flag for "Enable debug" set. Otherwise when that flag is clear, the kernel flags for the process using this SVC must have the "Force debug" flag set.

This SVC can only be used when a certain kernel state debug flag is non-zero(it's set to zero for retail).

#### KernelSetState

KernelSetState uses the 6th software-generated interrupt for any operation involving synchronization between cores.

| Type | Enabled for the NATIVE_FIRM ARM11 kernel | Enabled for the TWL_FIRM ARM11 kernel | Description |
|---|---|---|---|
| 0 | Yes | No | Arguments: u64 firmTitleID (the high 32-bits of that title ID (0 when using N3DS pm) have a special meaning on N3DS, they're otherwise ignored, see below). This initializes the programID for launching FIRM, then triggers launching FIRM. With New3DS kernel, it forces the firm title ID to be the New3DS NATIVE_FIRM, when the input firm title ID is 2. The high firm title ID is always set to `0x40138`. On New3DS, the kernel disables the additional New3DS cache hw prior to calling the firmlaunch function from the handler for the KernelSetState-types called via funcptr. |
| 1 | Yes | Yes | Does nothing. |
| 2 | Yes | Yes | Powers down the GPU and syncs with Process9 (waits for *(vu8 *)PXI_SYNC11 to be 1) during the process. On New3DS, the kernel disables the additional New3DS cache hw, when it's actually enabled, prior to executing the rest of the code from the handler for the KernelSetState-types called via funcptr. |
| 3 | Yes | No | Arguments: 0, void* address or 1. This used for initializing the `0x1000`-byte buffer used by the launched FIRM. When the first parameter is 1, this buffer is copied to the beginning of FCRAM at `0xE0000000`. When it is 0, this kernel buffer is mapped to the process address specified by the second argument. |
| 4 | No | Yes | This unmaps(?) the following virtual memory by writing value physaddr (where physaddr base is `0x80000000`) to the L1 MMU table entries: `0x00300000`..`0x04300000`, `0x08000000`..`0x0FE00000`, and `0x10000000`..`0xF8000000`. |
| 5 | Yes | Yes | Power state change. Takes one u32 parameter. 0: shutdown/reboot. hangs the Arm11. Used by kernelpanic and PTM. This makes all cores enter a WFI/B infinite loop. |
| 6 | Yes | No | Arguments: u32 what, u64 val. UNITINFO needs to be non-zero for what 1 and 2. If what is 0 or any invalid value, nothing is done. If it is 1, val != 0 is written to the global variable enabling ERR:F-format register dumps on user-mode CPU/VFP exceptions (the VFP exception handler acts as if this variable was always true and works on retail environments). The user handler, stack pointer to use for exception handling, and pointer to use for the exception info structure are contiguously located in either the thread's TLS, or if the handler is NULL, in the main thread's TLS, at offset `0x40`. If the specified stack pointer is 1, sp_usr - `0x5c` is used instead; if the specified exception info buffer is 1, sp_usr - `0x5c` is used instead, and if it is 0, - `0x5c` is used (`0x5c` is the size of the exception info structure that is being pushed). Configured by NS on startup on dev-units (default being 0 on non-debugger/jtag units) using the `0x000F0000` configuration block in the config savegame. If 2, kernelpanic will be called when svcBreak is used by a non-attached process. Configured by NS on startup on dev-units (default being 0 on non-debugger/jtag units) using the `0x000F0000` configuration block in the config savegame. If 3, this changes the scheduling/preemption mode (when no threads are being preempted, otherwise returns error `0xC8A01414`), see KResourceLimit for more details. |
| 7 | Yes | No | This triggers an MCU (hard) reboot. This reboot is triggered via device address `0x4A` on the second I2C bus (the MCU). Register address `0x20` is written to with value 4. This code will not return. On New3DS, the kernel disables the additional New3DS cache hw prior to calling the reboot function from the handler for the KernelSetState-types called via funcptr. |
| 8 | Yes | No | Hangs the Arm9, using a code path similar to the one used on firmlaunch. Used by PTM on shutdown/reboot. |
| 9 | Yes, implemented at some point after system-version v4.5. | ? | Arguments: u64 titleID. When creating a process, if the process has a non-zero TID equal to the parameter above (which is stored in a global variable), then KProcessHwInfo+0x32 ("process is the currently running app") is set to true. Used by NS conditionally based on the contents of the NS CFA. |
| 10 | Yes | ? | Arguments: u32 config. ConfigureNew3DSCPU. Only available for the New_3DS kernel. The actual code for processing this runs under the handler for the KernelSetState-types called via funcptr, which runs on all ARM11 cores. Only bit0-1 of the argument are used here. Bit 0 enables higher core clock, and bit 1 enables additional (L2) cache. This configures the hardware register for the flags listed here, among other code which uses the MPCore private memory region registers. |

#### GetSystemInfo

| SystemInfoType value | s32 param | Description |
|---|---|---|
| 0 | 0 | This writes the total used memory size in the following memory regions to out: APPLICATION, SYSTEM, and BASE. |
| 0 | 1 | This writes the total used memory size in the APPLICATION memory region to out. |
| 0 | 2 | This writes the total used memory size in the SYSTEM memory region to out. |
| 0 | 3 | This writes the total used memory size in the BASE memory region to out. |
| 2 | Unused | This writes the FCRAM memory used by the kernel to out. |
| 25 | Unused | This writes the total number of threads which were directly launched by the kernel, to out. No longer exists with some kernel version? |
| 26 | Unused | This writes the total number of processes which were directly launched by the kernel, to out. For the NATIVE_FIRM/SAFE_MODE_FIRM ARM11 kernel, this is normally 5, for processes sm, fs, pm, loader, and pxi. |

#### GetProcessInfo

Input:
- R0 = unused
- R1 = Handle process
- R2 = ProcessInfoType type

Output:
- R0 = Result
- R1 = output value lower word
- R2 = output value upper word

| ProcessInfoType value | Available since system version | Description |
|---|---|---|
| 0 |  | Returns the amount of private (code, data, regular heap) and shared memory used by the process + total supervisor-mode stack size + page-rounded size of the external handle table. This is the amount of physical memory the process is using, minus TLS, main thread stack and linear memory. |
| 1 |  | Returns the amount of <related unused field> + total supervisor-mode stack size + page-rounded size of the external handle table |
| 2 |  | Returns the amount of private (code, data, heap) memory used by the process + total supervisor-mode stack size + page-rounded size of the external handle table |
| 3 |  | Returns the amount of <related unused field> + total supervisor-mode stack size + page-rounded size of the external handle table |
| 4 |  | Returns the amount of handles in use by the process. |
| 5 |  | Returns the highest count of handles that have been open at once by the process |
| 6 |  | Returns *(u32*)(KProcess+0x234) which is always 0 |
| 7 |  | Returns the number of threads of the process |
| 8 |  | Returns the maximum number of threads which can be opened by this process (always 0) |
| 9-18 | 8.0.0-18 | This only returns error `0xD8E007ED`. |
| 19 | Stub: 8.0.0-18. Implementation: 11.3.0-X. | Originally this only returned `0xD8E007ED`. Now with v11.3 this returns the memregion for the process: out low u32 = KProcess "Kernel flags from the exheader kernel descriptors" & `0xF00` (memory region flag). High out u32 = 0. |
| 20 | 8.0.0-18 | low u32 = (`0x20000000` - <LINEAR virtual-memory base for this process>). That is, the output value is the value which can be added to LINEAR memory vaddrs for converting to physical-memory addrs. |
| 21 | 8.0.0-18. N3DS only. | Returns the VA -> PA conversion offset for the QTM static mem block reserved in the exheader (`0x800000`), otherwise 0 (+ error `0xE0E01BF4`) if it doesn't exist |
| 22 | 8.0.0-18. N3DS only. | Returns the base VA of the QTM static mem block reserved in the exheader, otherwise 0 (+ error `0xE0E01BF4`) if it doesn't exist |
| 23 | 8.0.0-18. N3DS only. | Returns the size of the QTM static mem block reserved in the exheader, otherwise 0 (+ error `0xE0E01BF4`) if it doesn't exist |

#### GetHandleInfo

| HandleInfoType value | Description |
|---|---|
| 0 | This returns the time in ticks the KProcess referenced by the handle was created. If a KProcess handle was not given, it will write whatever was in r5, r6 when the svc was called. |
| 1 | Get internal refcount for kernel object (not counting the one this SVC adds internally to operate), sign-extended to 64 bits. |
| 2 | Unimplemented, returns an uninitialized u64 variable (corresponding to r5-r6, which were not altered outside of userland). |
| `0x32107` | Returns (u64) 0. |

#### svc7B Backdoor

This saves SVC-mode SP+LR on the user-mode stack, then sets the SVC-mode SP to the user-mode SP. This then calls the specified code in SVC-mode. Once the called code returns, this pops the saved SP+LR off the stack for restoring the SVC-mode SP, then returns from the svc7b handler. Note that this svc7b handler does not disable IRQs, if any IRQs/context-switches occur while the SVC-mode SP is set to the user-mode one here, the ARM11-kernel will crash(which hangs the whole ARM11-side system).

#### svc `0x59`

Implemented with 11.3.0-X. Used with GSP module starting with that version. This always returns 0.

When input_flag is not `0x1`, it will use value `0x0` internally. When a state field already matches input_flag, this will immediately return. Otherwise, after this SVC finishes running, it will write input_flag to this state field. GSP module uses `0x0` for APPLICATION-memregionid and `0x1` for non-APPLICATION-memregionid.

This writes "`0x100` | <val>" to pdnregbase+`0x140`, where val depends on input_flag and a kernel state field for APPMEMTYPE.

When input_flag is `0x1` val is fixed:
- Old3DS: `0x3`
- New3DS: `0x460`

Otherwise, val depends on the kernel APPMEMTYPE state field:

| FIRM | APPMEMTYPE | val |
|---|---|---|
| Old3DS | 2 | `0x3` |
| Old3DS | 3 | `0x5` |
| Old3DS | 4 | `0x6` |
| Old3DS | Non-value-{2/3/4} | `0x7` |
| New3DS | 7 | `0x490` |
| New3DS | Non-value-7 | `0x4F0` |

This same register is also initialized during kernel boot starting with 3.0.0-5, with the following values:
- Old3DS: `0x103`
- New3DS: `0x550`

#### svc `0x5A`

Like what NWM did previously, this one does the following:

```
if (in_flag)
   CFG11_WIFICNT |= 1;
else
   CFG11_WIFICNT &= ~1;
```

### Kernel error-codes (from the SVC page)

See the Error codes section below.

| Error-code value | Description |
|---|---|
| `0x09401BFE` | Timeout occurred with svcWaitSynchronization*, when timeout is not ~0. |
| `0xC8601801` | No more unused/free synchronization objects left to use in a given object's linked list. (KEvent, KMutex, KTimer, KSemaphore, KAddressArbiter, KThread) |
| `0xC8601802` | No more unused/free KSharedMemory objects left to use in the KSharedMemory linked list - out of blocks |
| `0xC8601809` | No more unused/free KSessions left to use in the KSession linked list - out of sessions |
| `0xC860180A` | Not enough free memory available for memory allocation. |
| `0xC920181A` | The session was closed by the other process.. |
| `0xD0401834` | Max connections to port have been exceeded |
| `0xD8609013` | Unknown, probably reslimit related? |
| `0xD88007FA` | Returned if no KObjectName object in the linked list of such objects matches the port name provided to the svc. |
| `0xD8E007ED` | This indicates that a value is outside of the enum being used. |
| `0xD8E007F1` | This error indicates Misaligned address. |
| `0xD8E007F7` | This error indicates that the input handle used with the SVC does not exist in the process handle-table, or that the handle kernel object type does not match the type used by the SVC. |
| `0xD9000402` | Invalid memory permissions for input/output buffers, for svcStartInterProcessDma. |
| `0xD9001814` | Failed unprivileged load or store - wrong permissions on memory |
| `0xD9001BF7` | This error is returned when the kernel retrieves a pointer to a kernel object, but the object type doesn't match the desired one. |
| `0xD92007EA` | This error is returned when a process attempts to use svcCreateMemoryBlock when the process memorytype is the application memorytype, and when addr=0. |
| `0xE0E01BF5` | This indicates an invalid address was used. |
| `0xF8C007F4` | Invalid type/param0-param3 input for svcKernelSetState. This is also returned for those syscalls marked as stubs. |

## IPC

The 3DS software stack follows a server/client architecture, where common functionality is provided by global server processes through interfaces called ports and services. Applications can access this functionality by creating sessions to the provided services. Technically, this is implemented using interprocess communication (IPC).

### Concepts

#### Sessions

Sessions are communication channels consisting of a client and server, through which data can be exchanged in the form of a request and response, respectively. Through sessions, the standard IPC command protocol is implemented. Clients use their client session handle to send IPC commands to the server using svcSendSyncRequest, while servers use svcReplyAndReceive to reply. Client sessions can't be used with svcReplyAndReceive. In both cases, the kernel takes care of transferring IPC command data from the Thread Local Storage of the sending thread to the TLS of the receiving thread. Sessions can be created through svcCreateSession, which provides the caller with the client and server handles.

Sessions are used in their raw form to implement file handles. In this case, fs-module creates a raw session using svcCreateSession, and provides the "fs:USER" client with the resulting client session handle, keeping the server session handle for its own use. These sessions expose their own set of IPC commands which act on the file that was opened through fs:USER.

#### Ports

Ports are interfaces for managing multiple client sessions to the same high-level server. Ports are created through svcCreatePort, and can be global or private. A global port is created by passing a name for the port to svcCreatePort. Clients can start IPC sessions to global ports by connecting to the port using svcConnectToPort, passing the desired port name. If the port is private, it is not possible to create a session through svcConnectToPort - sessions can only be created if one has a handle to the port itself, obtained from the call to svcCreatePort. When a client wishes to connect to a port (i.e. create a session), the server must accept the new session using svcAcceptSession. The kernel notifies the server whenever a new session is incoming via the server's port handle. The server can wait for this notification through svcWaitSynchronization or svcReplyAndReceive.

The two global ports usually found on retail are "srv:" (service manager) and "err:f" (ErrDisp).

#### Services

Services are an abstraction of ports that are managed by service manager. Services cannot be connected to through svcConnectToPort, as the underlying port is a private port. The service name is instead entirely handled by service manager, and the kernel is not aware of it. Clients are instead expected to open a session to a service using the "srv:" port command GetServiceHandle. The client process must pass an access permission check for each service (by name) that it attempts to request a session with. These permissions are granted in the "service access control" of the title's extended header. A service is registered with service manager using the command RegisterService.

Internally, service manager creates services by creating a private port which it associates with the desired service name. The resulting server port handle is returned in the RegisterService response, for the server's own use (see ports). To create sessions to a service on behalf of a client, service manager uses svcCreateSessionToPort, passing the client port handle it obtained when creating the port, to the kernel. Service manager then returns the resulting session handle to the client in the GetServiceHandle response.

The majority of 3DS inter-process communication is implemented as services.

#### Shared Memory

Communication through port/service requests and replies may incur a big bottleneck when exchanging large amounts of data because the kernel needs to transfer the data between the two involved processes. There is hence a complementary feature to share the same physical memory between two processes. For this purpose, one process needs to create a block of shared memory using svcCreateMemoryBlock such that the other process can map it into its own virtual memory address space using svcMapMemoryBlock. The memory block handle for the latter is provided using a regular IPC command.

Many services use shared memory as a secondary command interface (e.g. GSP), the processing of which is triggered through an IPC request (cf. GSPGPU:TriggerCmdReqQueue).

### Message Structure

IPC requests are written to the Thread Local Storage at offset `0x80` and submitted using svcSendSyncRequest. If the kernel was able to dispatch the request, the server reply will be written to TLS+`0x80` before svcSendSyncRequest returns. By convention, the second word of the response data is an error code (or 0 on success). IPC requests and IPC replies follow the same structure.

Every IPC message starts with a u32 header code. Parameters (if any) are written following this header. There are "normal parameters", which are fixed-size words, and there are "translate parameters", which are of flexible size and each of which begins with a header. The entire command has the following structure:

| Word | Size | Description |
|---|---|---|
| 0 | 1 | Header code |
| 1 | x | Normal parameters |
| 1+x | y | Translate parameters |

The IPC message header has the following structure:

| Bits | Description |
|---|---|
| 0-5 | Total size in words of the translate parameters (=y). Note that this is in general different from the number of translate parameters |
| 6-11 | Number of normal parameters (=x) |
| 12-15 | Unused |
| 16-31 | Command ID |

When calling svcSendSyncRequest, the command id specifies a function specific to the target service to call. When calling svcReplyAndReceive, the command ID is generally ignored. However if it's `0xffff` (and 0 is passed for the reply target handle), the kernel will omit the IPC reply and just wait for incoming IPC requests.

Each translate parameter starts with a translation descriptor:

| Bits | Description |
|---|---|
| 1-3 | Translation type |

Translate parameters are modified/translated transparently by the kernel. They are used to transfer handles/buffers between the different processes.

The type of parameter is described by the bits 1-3 in the translation descriptor. Parameter types accepted for sending by the kernel are: 0, 1, 2, 5, 6, 7.

For replies, only 0, 1, 5, 6, 7 are allowed. In other words any type 2 fields must be zeroed before calling svcReplyAndReceive on the server-side. For replies, type 0, 1, and 2 are ignored. Types 5, 6, and 7 do something with the mem pointer upon reply. The type 0 descriptor can be used to ignore parameters. The number of parameters covered by a type-0 descriptor is (desc >> 26) + 1.

#### Handle Translation

Translation type 0 is used to send handles across processes. The corresponding translation descriptor has the following structure:

| Bits | Description |
|---|---|
| 4 | If set, the handles are closed for the caller. |
| 5 | If set, the following handles are replaced by the process ID. Otherwise, translate each handle between client and server. |
| 26-31 | Number of handles following this descriptor (minus one). |

Setting both bit4 and bit5 causes a kernel panic. Usage examples:

| Usual form | Description |
|---|---|
| `0x00000000 \| ((num_handles-1)<<26)` <handle 0> <handle 1> ... | Copies the given KHandles to the receiving process, i.e. creating new handles in the target process while keeping around the ones of the source process. When a handle value is `0x0`, value `0x0` is written to the destination cmdbuf without doing any actual handle-transfer. |
| `0x00000010 \| ((num_handles-1)<<26)` <handle 0> <handle 1> ... | Moves the given KHandles to the receiving process, i.e. creating new handles in the target process and closing the ones of the source process. When a handle value is `0x0`, value `0x0` is written to the destination cmdbuf without doing any actual handle-transfer. |
| `0x00000020` | Let kernel set value to calling process ProcessID. |

#### Static Buffer Translation

Each thread may set up up to 16 static buffer descriptors in their Thread Local Storage at offset `0x180`. These contain information about buffers in the thread's memory space that may be used for information exchange for communication with other processes. In particular, a static buffer descriptor encodes the address and size of a buffer.

Using IPC requests, data can be transferred from any location in the source process to one of the static buffers set up in the target process. This is done using a translation descriptor of type 1, which is followed by a pointer to the source data. The translation descriptor has the following structure:

| Bits | Description |
|---|---|
| 1-3 | Translation type (characteristically 1) |
| 10-13 | Static buffer index of the receiving process |
| 14-31 | Size in bytes of the transferred data. Specifying an amount larger than the target static buffer will result in a kernelpanic. |

When encountering such a translation descriptor, the kernel will look up the static buffer address and size corresponding to the given index and (if the buffer can hold the requested amount of data) will copy the data to the specified location.

Note that the translation descriptor and static buffer descriptor share the same layout. However, it is unknown whether the kernel ever reads fields other than the buffer address and size when dealing with static buffer descriptors.

Usage examples:

| Usual form | Description |
|---|---|
| `0x00000002 \| (size<<14) \| (static_buffer_id<<10)` | The corresponding value contains a ptr to a buffer of said size, that should be copied to an already set-up buffer in destination process at Thread Local Storage offset `0x180` + static_buffer_id*8. The static_buffer_id is only 4 bits, making it possible for at most up to 16 buffers in total per thread. |

#### Buffer Mapping Translation

The IPC subsystem can temporarily map a whole buffer of the sender's memory into the receiver's memory space. This is useful for large buffers, for which the overhead of copying static buffer data around would be too expensive.

This kind of translation is enabled by setting bit3 in the translation descriptor. The other two bits of what's documented as the translation type above are used to specify buffer access permissions of the source process.

Buffers will get mapped at virtual address `0x04000000`+ in the destination process. When this translation descriptor is submitted to the kernel through svcReplyAndReceive, the given buffer will be unmapped from the sending process(otherwise the buffer will be left mapped after the cmd-reply is finished). Regardless of the descriptor used here, the MMU-table entries for the source-process(from svcSendSyncRequest) buffers are not changed: memory permissions are left at the original while commands are being processed. The memory permissions for buffers at `0x04000000`+ is always RW-, regardless of the actual memory permissions for the source-process buffer. Bitmask `0xFFF`(low 12-bits) of the start address of each buffer for `0x04000000`+ is the same as bitmask `0xFFF` from the source-process buffer address.

The buffer address written into the destination cmdbuf by the kernel with svcSendSyncRequest is the allocated `0x04000000`+ buffer. When doing the same with svcSendSyncRequest, the buffer address is the same one from the source cmdbuf(`0x04000000`+).

The first and last pages of the buffer at `0x04000000`+ are allocated under the BASE memregion(with data being copied to/from the original source-process buffer as needed), with the rest being mapped to the original buffer physmem. When the source-process buffer is `0x1000`-byte aligned, the first page for `0x04000000`+ is mapped directly into the original buffer physmem instead of allocating BASE memory(likewise for the last page when the buffer size is `0x1000`-byte aligned).

Each buffer at `0x04000000`+ has 1 page of unmapped memory before and after the mapped memory, used for separating each buffer. Hence, the first buffer's page at `0x04000000`+ is always mapped starting at `0x04001000` not `0x04000000`.

| Bits | Description |
|---|---|
| 1-2 | Access permission flags for the source process: 1=read-only, 2=write-only, 3=read/write. Specifying 0 will cause a kernel panic. |
| 3 | Characteristically 1 for this translation type. |
| 4-31 | Size in bytes of the shared memory block. |

Usage examples:

| Usual form | Description |
|---|---|
| `0x00000008` | This command will cause a kernel panic. |
| `0x0000000A \| (size<<4)` | The corresponding value contains a ptr to a buffer of said size. The buffer specified by the source process must have read permission(tested on hardware with a read-only buffer). Used for input buffers. |
| `0x0000000C \| (size<<4)` | The corresponding value contains a ptr to a buffer of said size. The buffer specified by the source process must have write permission. Used for output buffers. In the destination process with the buffer mapped at `0x04000000`+, that buffer has same content as the buffer from the source buffer(like descriptor `0x0000000A`). When handling command requests this is handled the same way as `0x0000000A`, besides the descriptor type written into the dst cmdbuf and memory permissions. |
| `0x0000000E \| (size<<4)` | The corresponding value contains a ptr to a buffer of said size. The buffer specified by the source process must have read permission during cmd-request handling(write permission is checked during cmd-reply handling for the original buffer). Some calls like CECDU:WriteMessageWithHMAC use it, however it is unsure as to why. When handling command requests this is handled the same way as `0x0000000A`, and for handling command replies this is handled the same way as `0x0000000C`(besides the descriptor type written into the dst cmdbuf for both of these). |

#### Usage Examples for other Translation Types

| Type | Usual form | Description |
|---|---|---|
| 2 | `0x00000004 \| (size<<8) \| (static_buffer_id<<4)` | This is typically used for RW buffers over PXI, but any process can use this. The address written to the destination cmd-buf is a phys-addr for a table located in the corresponding static buffer of the receiving process (which must be provided by the latter, otherwise the kernel dereferences NULL). Each static buffer needs to be page-aligned and musn't exceed a page's length (kernelpanic otherwise). This table contains the phys-addrs for the actual data, the array entries have the following format: {u32 *datachunk_physaddr, u32 datachunk_bytesize}. |
| 3 | `0x00000006 \| (size<<8) \| (static_buffer_id<<4)` | Same as above except for read-only buffer. Prior(?) to the kernel version which implemented memory-permission checking for PXI buffers, this was unused and hence triggered a kernelpanic. |

### SVCs

#### svcReplyAndReceive

Signature:
`Result ReplyAndReceive(s32* index, Handle* handles, s32 handleCount, Handle replyTarget)`

In a single operation, sends a IPC reply and waits for a new request. handles should be a pointer to an array of handleCount handles. TODO: Are only port/session handles supported?

replyTarget should contain a handle to the session to send the reply to. (This is usually the session from which we received the previous request.)

If replyTarget is 0, no reply and the call will simply wait for an incoming event. TODO: It doesn't seem like the `0xFFFF0000` command id mentioned in the above sections is necessary, but needs confirmation.

Upon returning, index will contain an index into handles specifying which object changed state.
- If it's a server port endpoint, it means that there is a new incoming connection on that port which should be accepted using svcAcceptSession.
- If it's a server session endpoint it means that we received a request from that session and should process and then reply to it by calling svcReplyAndReceive again with replyTarget set to that session's handle.

An example of a server svcReplyAndReceive loop is:

```c
#define MAX_CLIENTS 4
Handle server_port = ...;
s32 requesting_index;
Handle handles[1 + MAX_CLIENTS] = { server_port };
s32 connected_clients = 0;
Handle reply_target = 0;

while (true) {
    Result res = svcReplyAndReceive(&requesting_index, handles, 1 + connected_clients, reply_target);

    if (res == 0xC920181A) {
        // Session was closed by remote
        // TODO: Handle disconnects
        reply_target = 0;
        continue;
    }

    if (requesting_index == 0) {
        // New connection in server_port
        ASSERT(connected_client < MAX_CLIENTS);
        svcAcceptSession(&handles[1 + connected_clients++], server_port);
        reply_target = 0;
        continue;
    }

    reply_target = handles[requesting_index];

    // Handle command here and write reply to command buffer
}
```

## Error codes

All system error codes follow a shared format.

| Bits | Description |
|---|---|
| 0-9 | Description |
| 10-17 | Module |
| 21-26 | Summary |
| 27-31 | Level |

For the description field, codes in range 1000(?)~1023 is common to all modules, while codes outside this range are defined independently by each module.

Description ranges: (some if not all of these could be specifically for fs-module)

| Num | Description |
|---|---|
| 100-179 | Not found |
| 130-179 (subset of previous) | Media not found |
| 180-199 | Exists already |
| 200-219 | Not enough space |
| 220-229 | Invalidated archive |
| 230-339 | Unacceptable |
| 260-279 (subset of previous) | Write protected |
| 360-389 | Bad format |
| 390-399 | Verification failure |
| 600-629 | Out of resources |
| 630-660 | Access denied |
| 700-729 | Invalid argument |
| 730-749 | Not initialized |
| 750-759 | Already initialized |
| 760-779 | Not supported |

Description values:

| Num | Description |
|---|---|
| 0 | Success |
| 2 | Invalid memory permissions (kernel) |
| 4 | Invalid ticket version (AM) |
| 5 | Invalid string length. This error is returned when service name length is greater than 8 or zero. (srv) |
| 6 | Access denied. This error is returned when you request a service that you don't have access to. (srv) |
| 7 | String size does not match string contents. This error is returned when service name contains an unexpected null byte. (srv) |
| 8 | Camera already in use/busy (qtm). |
| 10 | Not enough memory (os) |
| 26 | Session closed by remote (os) |
| 32 | Empty CIA? (AM) |
| 37 | Invalid NCCH? (AM) |
| 39 | Invalid title version (AM) |
| 43 | Database doesn't exist/failed to open (AM) |
| 44 | Trying to uninstall system-app (AM) |
| 47 | Invalid command header (OS) |
| 101 | Archive not mounted/mount-point not found (fs) |
| 105 | Request timed out (http) |
| 106 | Invalid signature/CIA? (AM) |
| 120 | Title/object not found? (fs) |
| 141 | Gamecard not inserted? (fs) |
| 230 | Invalid open-flags / permissions? (fs) |
| 271 | Invalid configuration (mvd). |
| 391 | NCCH hash-check failed? (fs) |
| 392 | RSA/AES-MAC verification failed? (fs) |
| 393 | Invalid database? (AM) |
| 395 | RomFS/Savedata hash-check failed? (fs) |
| 630 | Command not allowed / missing permissions? (fs) |
| 702 | Invalid path? (fs) |
| 761 | Incorrect read-size for ExeFS? (fs) |
| 1000 | Invalid selection |
| 1001 | Too large |
| 1002 | Not authorized |
| 1003 | Already done |
| 1004 | Invalid size |
| 1005 | Invalid enum value |
| 1006 | Invalid combination |
| 1007 | No data |
| 1008 | Busy |
| 1009 | Misaligned address |
| 1010 | Misaligned size |
| 1011 | Out of memory |
| 1012 | Not implemented |
| 1013 | Invalid address |
| 1014 | Invalid pointer |
| 1015 | Invalid handle |
| 1016 | Not initialized |
| 1017 | Already initialized |
| 1018 | Not found |
| 1019 | Cancel requested |
| 1020 | Already exists |
| 1021 | Out of range |
| 1022 | Timeout |
| 1023 | Invalid result value |

Summary values:

| Num | Description |
|---|---|
| 0 | Success |
| 1 | Nothing happened |
| 2 | Would block |
| 3 | Out of resource |
| 4 | Not found |
| 5 | Invalid state |
| 6 | Not supported |
| 7 | Invalid argument |
| 8 | Wrong argument |
| 9 | Canceled |
| 10 | Status changed |
| 11 | Internal |
| 63 | Invalid result value |

Module values:

| Num | Description |
|---|---|
| 0 | Common |
| 1 | Kernel |
| 2 | Util |
| 3 | File server |
| 4 | Loader server |
| 5 | TCB |
| 6 | OS |
| 7 | DBG |
| 8 | DMNT |
| 9 | PDN |
| 10 | GSP |
| 11 | I2C |
| 12 | GPIO |
| 13 | DD |
| 14 | CODEC |
| 15 | SPI |
| 16 | PXI |
| 17 | FS |
| 18 | DI |
| 19 | HID |
| 20 | CAM |
| 21 | PI |
| 22 | PM |
| 23 | PM_LOW |
| 24 | FSI |
| 25 | SRV |
| 26 | NDM |
| 27 | NWM |
| 28 | SOC |
| 29 | LDR |
| 30 | ACC |
| 31 | RomFS |
| 32 | AM |
| 33 | HIO |
| 34 | Updater |
| 35 | MIC |
| 36 | FND |
| 37 | MP |
| 38 | MPWL |
| 39 | AC |
| 40 | HTTP |
| 41 | DSP |
| 42 | SND |
| 43 | DLP |
| 44 | HIO_LOW |
| 45 | CSND |
| 46 | SSL |
| 47 | AM_LOW |
| 48 | NEX |
| 49 | Friends |
| 50 | RDT |
| 51 | Applet |
| 52 | NIM |
| 53 | PTM |
| 54 | MIDI |
| 55 | MC |
| 56 | SWC |
| 57 | FatFS |
| 58 | NGC |
| 59 | CARD |
| 60 | CARDNOR |
| 61 | SDMC |
| 62 | BOSS |
| 63 | DBM |
| 64 | Config |
| 65 | PS |
| 66 | CEC |
| 67 | IR |
| 68 | UDS |
| 69 | PL |
| 70 | CUP |
| 71 | Gyroscope |
| 72 | MCU |
| 73 | NS |
| 74 | News |
| 75 | RO |
| 76 | GD |
| 77 | Card SPI |
| 78 | EC |
| 79 | Web Browser |
| 80 | Test |
| 81 | ENC |
| 82 | PIA |
| 83 | ACT |
| 84 | VCTL |
| 85 | OLV |
| 86 | NEIA |
| 87 | NPNS |
| 90 | AVD |
| 91 | L2B |
| 92 | MVD |
| 93 | NFC |
| 94 | UART |
| 95 | SPM |
| 96 | QTM |
| 97 | NFP (amiibo) |
| 254 | Application |
| 255 | Invalid result value |

Level values:

| Num | Description |
|---|---|
| 0 | Success |
| 1 | Info |
| 25 | Status |
| 26 | Temporary |
| 27 | Permanent |
| 28 | Usage |
| 29 | Reinitialize |
| 30 | Reset |
| 31 | Fatal |

## Services API

Nintendo provides application developers with an API, which communicate with certain services. Services, in this sense, are system processes running in the background which wait for incoming requests. When a process wants to communicate with a service, it first needs to get a handle to the named service, and then it can communicate with the service via interprocess communication. Each service has a name up to 8 characters, for example nim:u.

Handles for services are retrieved from the service manager port, srv:. Services are an abstraction of ports, they operate the same way except regular ports can have their handles retrieved directly from a SVC.

For a description of how commands and arguments are passed to services, see IPC Command Structure.

List of services (grouped by the process which provides them):

| Old3ds | Services | Service names | Notes |
|---|---|---|---|
| Yes | Filesystem services | fs:USER, fs:LDR, fs:REG | USER: normal applications and system modules, LDR: loader, REG: register |
| Yes | Process Services | ps:ps |  |
| Yes | PXI Services | PxiFS0, PxiFS1, PxiFSB, PxiFSR, PxiPM, pxi:am9, pxi:dev, pxi:mc, pxi:ps9 |  |
| Yes | Application Manager Services | am:app, am:net, am:u, am:sys, am:pipe | app: am for applications, net: network installation (nim), u: local installation, sys: am for system titles, pipe: not an actual port (internally used to represent the FSFile-like interface) |
| Yes | Process Manager Services | pm:app, pm:dbg | app: launching titles, dbg: launching titles with debugging enabled |
| Yes | NIM Services | nim:aoc, nim:ndm, nim:s, nim:u | aoc: DLC, ndm: for ndm, s: for eShop, u: for updater |
| Yes | Config Services | cfg:u, cfg:s, cfg:i, cfg:nor | u: for user, s: for system, i: for initialization/formatting, nor: accesses wifi SPI flash |
| Yes | NS and APT Services | ns:s, ns:p, ns:c, APT:A, APT:S, APT:U | ns:s: for system, ns:p: power (shutdown/reboot), ns:c: ?, APT:A: application, APT:S: system, APT:U: user |
| Yes | RO Services | ldr:ro |  |
| Yes | NDM Services | ndm:u |  |
| Yes | CSND Services | csnd:SND |  |
| Yes | Camera Services | cam:u, y2r:u, cam:s, cam:c, cam:q (New3DS only) |  |
| Yes | Codec Services | cdc:HID, cdc:MIC, cdc:CSN, cdc:DSP, cdc:LGY, cdc:CHK | HID: human interface device, MIC: microphone, CSN: for csnd?, DSP: for dsp?, LGY: legacy (some kind of backwards compat?), CHK: ? |
| Yes | DLP Services | dlp:CLNT, dlp:FKCL, dlp:SRVR | CLNT: client, FKCL: fake client, SRVR: server |
| Yes | DSP Services | dsp::DSP |  |
| Yes | GSP Services | gsp::Lcd, gsp::Gpu | Lcd: LCD control, Gpu: GPU control |
| Yes | BOSS Services | boss:U, boss:P, boss:M | U: user, P: privileged, M: for ndm |
| Yes | CECD Services | cecd:u, cecd:s, cecd:ndm | u: user, s: system, ndm: for ndm |
| Yes | IR Services | ir:u, ir:USER, ir:rst |  |
| Yes | I2C Services | i2c::MCU, i2c::CAM, i2c::LCD, i2c::DEB, i2c::HID, i2c::IR, i2c::EEP, i2c::NFC, i2c::QTM |  |
| Yes | GPIO Services | gpio:CDC, gpio:MCU, gpio:HID, gpio:NWM, gpio:IR, gpio:NFC, gpio:QTM |  |
| Yes | HID Services | hid:NFC, hid:QTM, hid:SPVR, hid:USER | NFC: near-field communication (amiibo), QTM: head tracking device (related to QTM Services)?, SPVR: system privileged? |
| Yes | PTM Services | ptm:gets, ptm:play, ptm:s, ptm:sets, ptm:sysm, ptm:u | gets: get system time, play: play history, s: system, sets: set system time, sysm: system menu (homemenu/testmenu), u: user |
| Yes | NWM Services | nwm::CEC, nwm::EXT, nwm::INF, nwm::SAP, nwm::SOC, nwm::TST, nwm::UDS | CEC: streetpass, EXT: ?, INF: infrastructure, SAP: ?, SOC: socket, UDS: local WLAN, TST: ? |
| Yes | HTTP Services | http:C | C: connection |
| Yes | SSL Services | ssl:C | C: connection |
| Yes | Socket Services | soc:P, soc:U | P: privileged, U: user |
| Yes | AC Services | ac:i, ac:u | i: internal, u: user |
| Yes | Friend Services | frd:a, frd:n, frd:u | a: admin, n: for ndm, u: user |
| Yes | News Services | news:s, news:u | s: system, u:user |
| Yes | PDN Services | pdn:s, pdn:d, pdn:i, pdn:g, pdn:c |  |
| Yes | SPI Services | SPI::NOR, SPI::CD2, SPI::CS2, SPI::CS3, SPI::DEF |  |
| Yes | Loader Services | Loader |  |
| Yes | MCU Services | mcu::CAM, mcu::GPU, mcu::HID, mcu::RTC, mcu::SND, mcu::NWM, mcu::HWC, mcu::PLS, mcu::CDC |  |
| Yes | MIC Services | mic:u |  |
| Yes | ACT Services | act:a, act:u | a: admin, u: user |
| Yes | MP Services | mp:u |  |
| Yes | NFC Services | nfc:dev, nfc:m, nfc:p, nfc:r, nfc:s, nfc:u | dev: developer, m: ? p: passthrough?, r: raw?, s: system, u: user |
| No | MVD Services |  |  |
| No | QTM Services |  |  |

List of PXI services:
- Filesystem services PXI
- Process Services PXI
- Application Manager Services PXI
- Process Manager Services PXI
- Development Services PXI
- Gamecard Services PXI
- Legacy FIRM PXI (TWL_FIRM/AGB_FIRM)

List of ports:
- ErrDisp
- Services

See Error codes.

## Mysteries

The following is a list of mysteries.

### General
- What is the CTR abbreviation?
  - C may stand for Chiheisen ("horizon" in Japanese, the O3DS's codename being "Project Horizon").
    - Not true, Horizon refers to the OS.
  - CTR stands for Citrus.

### Hardware
- Why are there two CTRCARD controllers?
  - Background: Also DSi SoC pinout shows evidence of dual NTRCARD controllers on the final DSi SoC. (This was a planned feature of the DSi before being axed later in development)
- Why are there two EMMC controllers?
  - Theory: At some point during 3DS hardware development there was an idea to split up CTR and TWL nand into two different chips.
- Is there a JTAG?
- Is there more than one revision of the bootrom?
  - Background: Bootrom visible portion has been dumped on the entire 3DS Family (3DS, 3DSXL, 2DS, New3DS, New3DSXL, New2DSXL), and even a prototype board from April(?) 2010. All matching exactly.
- What is the EMMC controller @ `0x10100000` doing?
  - Background: There's dead code in NWM referencing it.
- Why did they put NTRCARD accessible from ARM11?
  - Theory: At some point during 3DS hardware development there was a concept where ARM11 ran a menu with DS(i) icons while ARM9 was in TWL mode.
- Is there a secret message embedded in the 3DS keyscrambler constant?
  - Background: TWL key scrambler constant was "Nintendo Co., Ltd" in Japanese ("任天堂株式会社"), UTF-16LE encoded, with byte order mark. The 3DS key scrambler constant, by comparison, is random-looking.
- What is the PDN abbreviation?
  - PowerDowN
- How does Nintendo reflash bricked systems?
  - Before trying to boot from NAND, the bootrom checks to see if a key combination (Start + Select + X) is being held, and whether the shell is closed. If so, it tries to boot from an inserted NTR (Nintendo DS) cartridge. This allows to execute a FIRM that is probably used by Nintendo to reflash the system.

### Software
- What was the problem in "initial program loader" that was mentioned in an FCC filing by Nintendo for 2DS?
  - Background: http://www.neogaf.com/forum/showthread.php?t=814624&page=1
  - This could be referring to the ROM on the AR6K wireless chip:
    - Some 2DS units have the WiFi chip soldered directly to the board (such as the 2DS in this FCC filing: https://fccid.link/BKE/FTR001N), and some do not.
    - The AR6K ROM only acts as an initial loader.
    - Maybe some AR6K-family devices allow signature checks on the firmware? Or maybe some registers weren't write-once but should have been?
- What did SVC `0x74` in the ARM11 kernel do before it got stubbed?
- What is the PTM abbreviation?
  - PlayTime Management
- Why is the DTCM not used anywhere except bootrom?
  - Background: Bootrom is known to use part of DTCM as state, memsetting it to 0 when it's done. After that, it is never used again.
- How is CTRAging launched during factory setup?
  - Background: No TestMenu version is capable of launching CTRAging directly: O3DS factory TestMenu can only launch DevMenu installed on NAND, the inserted cartridge and the TWL/AGB test apps; N3DS factory TestMenu can only launch DevMenu installed on NAND, the inserted cartridge and System Settings.
  - Theory: NtrBoot another time
- Why are there 4 stubbed syscalls named SendSyncRequest1-4?
- Is there a deterministic formula for calculating the Movable.sed KeyY high u64?
  - Background: We know now that the high 4 bytes of KeyY can be reliably estimated to be 1/5th of the LocalFriendCodeSeed (low 8 bytes of KeyY), which is close enough to brute force. However, the actual value is usually about 0-4000 units off the actual high u32 of the KeyY (called msed3 in the seedminer implementation). Could there possibly be a deterministic formula given this 1/5 ratio is so close to the correct value? It's difficult to imagine this is just a coincidence.

## Kernel ABI

### Calling Convention

Seems to be AAPCS-based (with modifications)

### Overview

Inputs:
- r0–r3: Argument / Scratch registers (caller-saved), inherited from AAPCS. If an input is to be placed on the stack, it will instead use the next free register starting from r0.

Outputs:
- r0-r1: Result, inherited from AAPCS. If multiple outputs are returned (e.g., ControlMemory), they are placed in consecutive registers starting from r0.

### Example

`Result ControlMemory(uintptr_t* out, uintptr_t addr0, uintptr_t addr1, size_t size, MemoryOperation operation, MemoryPermission permissions)`

Inputs — following standard AAPCS register selection:
```
; r1 -> addr0
; r2 -> addr1
; r3 -> size
```

As there are still more arguments, the next free registers are selected starting from r0:
```
; r0 -> operation
; r4 -> permissions
```

Outputs:
```
; r0 -> Result
; r1 -> uintptr_t out
```

### System calls

| ID | Name | Inputs | Outputs |
|---|---|---|---|
| `0x01` | ControlMemory | r0: MemoryOperation operation; r1: u32/void* addr0; r2: u32/void* addr1; r3: u32 size; r4: MemoryPermission permissions | r0: Result; r1: u32/void* addr_out |
| `0x02` | QueryMemory | r2?: u32/void* addr | r0: Result; r1: u32 base_process_virtual_address; r2: u32 size; r3: MemoryPermission permission; r4: MemoryState state; r5: PageFlags page_flags |
| `0x03` | ExitProcess | None | None, doesn't return |
| `0x04` | GetProcessAffinityMask | r0: [out] u8* affinitymask; r1: Handle<KProcess> process; r2: s32 processorcount | r0: Result |
| `0x05` | SetProcessAffinityMask | r0: Handle<KProcess> process; r1: [in] const u8* affinitymask; r2: s32 processorcount | r0: Result |
| `0x06` | GetProcessIdealProcessor | r1?: Handle<KProcess> process | r0: Result; r1: s32 processorid; r2: Clobbered? |
| `0x07` | SetProcessIdealProcessor | r0: Handle<KProcess> process; r1: s32 processorid | r0: Result |
| `0x08` | CreateThread | r0: s32 thread_priority; r1: ThreadFunc entrypoint; r2: u32 arg; r3: u32/void* stack_top; r4: s32 processor_id | r0: Result; r1: Handle<KThread> thread_handle |
| `0x09` | ExitThread | None | None, doesn't return |
| `0x0A` | SleepThread | r0-r1: s64 nanoseconds | None |
| `0x0B` | GetThreadPriority | r0: Ignored?; r1: Handle thread_handle | r0: Result; r1: s32 thread_priority; r2: Clobbered? |
| `0x0C` | SetThreadPriority | r0: Handle<KThread> thread_handle; r1: s32 thread_priority | r0: Result |
| `0x0D` | GetThreadAffinityMask | r0: [out] u8* affinitymask; r1: Handle<KThread> thread_handle; r2: s32 processorcount | r0: Result |
| `0x0E` | SetThreadAffinityMask | r0: Handle<KThread> thread_handle; r1: [in] const u8* affinitymask; r2: s32 processorcount | r0: Result |
| `0x0F` | GetThreadIdealProcessor | r0: Ignored?; r1: Handle<KThread> thread_handle | r0: Result; r1: s32 processorid |
| `0x10` | SetThreadIdealProcessor | r0: Handle<KThread> thread_handle; r1: s32 processorid | r0: Result |
| `0x11` | GetProcessorID | None | r0: s32 processorid |
| `0x24` | WaitSynchronization1 | r0: Handle<KSynchronizationObject> handle; r2-r3: s64 timeout | r0: Result |
| `0x1B` | SetTimer | Timer handle, initial_low, interval_low, initial_high, interval_high | Result |
| `0x28` | GetSystemTick | None | r0: Low 32 bits of the tick count; r1: High 32 bits of the tick count |
| `0x2D` | ConnectToPort | ??; r1: pointer to port name | r0: Result; r1: handle to KClientSession |
| `0x32` | SendSyncRequest | r0: handle to KClientSession | r0: Result |

## Titles With Code Symbols

This page lists titles containing any kind of useful symbol information.

| Title name | Notes |
|---|---|
| Brunswick Pro Bowling | Contains an ELF binary with full symbol information in its RomFS root |
| Fire Emblem: If/Fates | All released versions of the game contain "name.StackTrace" and "addr.StackTrace" files in the "debug" folder in the RomFS, which provide full function names/signatures for the game's code.bin |
| Inazuma Eleven 3 Lightning Bolt / Team Ogre Attacks / Bomb Blast | CRO/CRS contains symbols |
| Mario & Luigi: Bowser's Inside Story + Bowser Jr's Journey | CRO/CRS contains symbols |
| Mario Kart 7 | Only the DLP-child has symbols, not the main app/update-title |
| Megaman Legacy Collection | CRO/CRS contains symbols |
| Nintendogs | Only the Korean and Taiwan localizations contain full symbol information in RomFS:/debug/memmap.txt |
| Pokémon Sun and Moon (demo) | CROs and ExeFS code binary contain symbols |
| Puzzle & Dragons Z + Puzzle & Dragons Super Mario Bros. Edition | CRO/CRS contains symbols |
| Rhythm Thief & the Emperor's Treasure | Code binary contains debug strings (the calls to functions referring to them are replaced by nops, though) |
| Steel Diver: Sub Wars | Newer versions of the update-title don't have the "map" file any more |
| Super Smash Bros. | CRO/CRS contains symbols |
| The Amazing Spider-Man | Contains an ELF binary with full symbol information in its RomFS root |
| Chibi-Robo! Photo Finder | ExeFS code binary some result code symbols for boss, friends, and ac. |
| Tank Troopers | RomFS contains file 'map_release' which contains symbols for the code binary, similar to Steel Diver: Sub Wars. The addresses do not seem to line up correctly though(?) |

## IPCCommandExample2

Adapted from PS:EncryptDecryptAes to illustrate the new IPC command templates.

### Request

- Header code [`0x00040204`]
- Size in bytes
- Destination size in bytes (Unused)
- IV / CTR
- IV / CTR
- IV / CTR
- IV / CTR
- u8 Algorithm Type (0..5)
- u8 Key Type (0..7)
- mapped buffer descriptor ( bytes) + pointer word: Source pointer
- mapped buffer descriptor ( bytes) + pointer word: Destination pointer

### Response

- Header code [`0x00040144`]
- Result code (values `2`-`5`: see Error codes)

### Description

This is a wrapper for PSPXI:EncryptDecryptAes. Before using this PSPXI command, PS module will check whether the algorithm type is AES-CCM. PS module will return error-code `0xC90107E8` when the algorithm type is AES-CCM, since PSPXI:EncryptDecryptAes doesn't support AES-CCM. When the algorithm type is AES-CBC, PS module will clear the low 4-bits of the data size.

## IPCCommandExample

### Request

- Header code [`0x00040080`]
- GPU address based at `0x1EB00000`, must be word-aligned
- `1` = Size, must be <=`0x80` and word-aligned

The handler expects `0x100` bytes of static buffer data after the beginning of the command buffer:

- Header code [`0x00040080`]
- static buffer descriptor (id 0) + pointer word: Output buffer address

### Response

- Header code
- Result code
- static buffer descriptor (id 0) + pointer word: Output data pointer

### Description

The GPU register offset must be <`0x420000`.

## Process Manager Ports

The source page is a redirect to "Process Manager Services". No content of its own.

## RPC Command Structure

The source page is a redirect to "IPC Command Structure". No content of its own.

## IPC Command Structure

The source page is a redirect to "IPC#Message_Structure" (see the IPC → Message Structure section above). No content of its own.

## SRV

The source page is a redirect to "Services" (see the Services API section above). No content of its own.

Service-manager (SRV) facts available elsewhere in the source:
- The service manager is reachable through the global port "srv:" (the service manager).
- Clients open sessions to a service using the "srv:" port command `GetServiceHandle`; the client process must pass an access permission check for each service (by name), granted in the "service access control" of the title's extended header.
- A service is registered with the service manager using the command `RegisterService`; the service manager creates a private port for the service and returns the server port handle in the RegisterService response.
- To create sessions to a service on behalf of a client, the service manager uses svcCreateSessionToPort with the client port handle, and returns the resulting session handle to the client in the GetServiceHandle response.
- Service names are up to 8 characters; srv returns error description 5 (service name length greater than 8 or zero), 6 (access denied), and 7 (unexpected null byte in service name).
- No dedicated SRV command table exists in this source input.

## ServiceManager

The source page is a redirect to "Services" (see the Services API section above). No content of its own.
