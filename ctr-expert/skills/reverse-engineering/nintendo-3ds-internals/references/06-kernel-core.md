# 3DS Kernel Core, Memory Management, Threads and Interrupts

## Multi-threading

This page documents all kernel functionality for managing multiple processes and threads as well as handling synchronization between them.

### Processes

Each process is given an array of kernel capability descriptors upon creation (see CreateProcess). Official software forwards the descriptors specified in the NCCH exheader.

Any process can only use SVCs which are enabled in its kernel capability descriptors. This is enforced by the ARM11 kernel SVC handler by checking the syscall access control mask stored on the SVC-mode stack. If the SVC isn't enabled, a `kernelpanic()` is triggered. Each process has a separate SVC-mode stack; this stack and the syscall access mask stored here are initialized when the process is started. Applications normally only have access to SVCs `<=0x3D`, however not all SVCs `<=0x3D` are accessible to the application. The majority of the SVCs accessible to applications are unused by the application.

Each process has a separate handle-table, the size of which is stored in the kernel capability descriptor. The handles in a handle-table can't be used in the context of other processes, since those handles don't exist in other handle-tables.

`0xFFFF8001` is a handle alias for the current process.

Calling svcBreak on retail will only terminate the process which called this SVC.

### Usage

#### CreateCodeSet
(behavior unconfirmed)

Allocates memory for a process according to the given CodeSetInfo contents and copies the segment data from the given memory locations to the allocated memory.

#### CreateProcess
(behavior unconfirmed)

Sets up a process using the segments managed by the given CodeSet handle.

This system call furthermore processes the kernel capabilities from the ExHeader, hence setting up virtual address mappings, CPU clock frequency/L2 cache configuration, and other things.

#### Run
(behavior unconfirmed)

Sets up the main process thread and appends it to the scheduler queue.

The argc, argv, and envp fields from the given StartupInfo structure are ignored.

### struct CodeSetInfo

All addresses are given virtual for the process to be created. All sizes are given in `0x1000`-pages.

| Type | Field |
|---|---|
| u8[8] | Codeset Name |
| u16 | Unknown, this is written to field `0x5A` of KCodeSet |
| u16 | Unknown/padding |
| u32 | Unknown/padding |
| u32 | .text addr |
| u32 | .text size |
| u32 | .rodata start |
| u32 | .rodata size |
| u32 | RW addr (.data + .bss) |
| u32 | RW size (.data + .bss) |
| u32 | Total .text pages |
| u32 | Total .rodata pages |
| u32 | Total RW pages (.data + .bss) |
| u32 | Unknown/padding |
| u8[8] | Program ID |

### Threads

For Kernel implementation details, see KThread.

Though it is possible to run multi-threaded programs, running those on different cores is not possible "as-is". One core is always dedicated to the OS, hence you will never get 100% of both cores.

Using CloseHandle() with a KThread handle will terminate the specified thread only if the reference count reaches 0.

Lower priority values give the thread higher priority. For userland apps, priorities between `0x18` and `0x3F` are allowed. The priority of the app's main thread seems to be `0x30`.

The appcore thread scheduler, in typical real-time operating system fashion, implements a simple preemptive algorithm based around multiple thread priority levels. This algorithm guarantees that the currently executing thread is always the highest priority runnable thread (also known as SCHED_FIFO). In other words, a thread will be interrupted (preempted) if and only if a higher priority thread is woken up, by means of an event (i.e. svcSendSyncRequest) or similar. Contrary to typical desktop operating systems, no timeslice-based scheduling is performed, which means that if a thread uses up all available CPU time (for example if it enters an endless loop), all other threads with equal or lower priority that run on the same CPU core won't get a chance to run. Yielding to other threads is otherwise done by means of synchronization primitives (thread sleep, mutex, address arbiter, etc.). Address arbiters can be used to implement process-local synchronization primitives.

`0xFFFF8000` is a handle alias for the currently active thread.

#### CreateThread
svc : `0x08`

Signature:

```
Result CreateThread(Handle* thread, func entrypoint, u32 arg, u32 stacktop, s32 threadpriority, s32 processorid);
```

Configuration:

| Register | Value |
|---|---|
| R0 | s32 threadpriority |
| R1 | func entrypoint |
| R2 | u32 arg |
| R3 | u32 stacktop |
| R4 | s32 processorid |

Result: `result=R0`; `Handle* thread=R1`.

Details:

Creates a new thread in the current process which will begin execution at the given entrypoint. The SP CPU register will be initialized to stacktop, while r0 will be initialized to the given arg.

The input address used for Entrypoint_Param and StackTop are normally the same, but they may be chosen arbitrarily. For the main thread (created in svcRun), the Entrypoint_Param is value 0.

The stacktop must be aligned to `0x8`-bytes, otherwise when not aligned to `0x8`-bytes the ARM11 kernel clears the low 3-bits of the stacktop address.

The processorid parameter specifies which processor the thread can run on. Non-negative values correspond to a specific CPU. (e.g. 0 for the Appcore and 1 for the Syscore on Old3DS. On New3DS, IDs 2 and 3 are also valid, referring to the 2 additional CPU cores) Special value -1 means all CPUs, and -2 means the default CPU for the process (Read from the Exheader, usually 0 for applications, 1 for system services). Games usually create threads using -2.

The thread priority value must be in the range `0x0`..`0x3F`. Otherwise, error `0xE0E01BFD` is returned.

With the Old3DS kernel, the s32 processorid must be `<=2` (for the processorid validation check in the kernel). With the New3DS kernel, the processorid validation check requires processorid to be less than or equal to `<total cores(MPCore "SCU Configuration Register" CPU number value + 1)>`, and a number of additional constraints apply: When `processorid==0x2` and the process is not a BASE mem-region process, exheader kernel-flags bitmask `0x2000` must be set (otherwise error `0xD9001BEA` is returned). When `processorid==0x3` and the process is not a BASE mem-region process, error `0xD9001BEA` is returned. These are the only restriction checks done by the kernel for processorid.

#### ExitThread
svc : `0x09`

Signature: `void ExitThread(void);`

Makes the currently running thread exit. When a thread exits, all mutex objects it owns are released and made available to other threads.

#### SleepThread
svc : `0x0A`

Signature: `void SleepThread(s64 nanoseconds);`

#### GetThreadPriority
svc : `0x0B`

Signature: `Result GetThreadPriority(s32* priority, Handle thread);`

```asm
.global svcGetThreadPriority
.type svcGetThreadPriority, %function
svcGetThreadPriority:
	str r0, [sp, #-0x4]!
	svc 0x0B
	ldr r3, [sp], #4
	str r1, [r3]
	bx  lr
```

#### SetThreadPriority
svc : `0x0C`

Signature: `Result SetThreadPriority(Handle thread, s32 priority);`

#### OpenThread
svc : `0x34`

Signature: `Result OpenThread(Handle* thread, Handle process, u32 threadId);`

#### GetProcessIdOfThread
svc : `0x36`

Signature: `Result GetProcessIdOfThread(u32* processId, Handle thread);`

#### GetThreadId
svc : `0x37`

Signature: `Result GetThreadId(u32* threadId, Handle thread);`

#### GetThreadInfo
svc : `0x2C`

Signature: `Result GetThreadInfo(s64* out, Handle thread, ThreadInfoType type);`

Details: This requests always return an error when called, it only checks if the handle is a thread or not. Hence, it will return `0xD8E007ED` (BAD_ENUM) if the Handle is a Thread Handle, `0xD8E007F7` (BAD_HANDLE) if it isn't.

#### GetThreadContext
svc : `0x3B`

Signature: `Result GetThreadContext(ThreadContext* context, Handle thread);`

Details: Stubbed?

### Core affinity

The cores are numbered from 0 to 1 for Old 3DS and 0 to 3 for the new 3DS.

#### GetThreadAffinityMask
svc : `0x0D`

Signature: `Result GetThreadAffinityMask(u8* affinitymask, Handle thread, s32 processorcount);`

#### SetThreadAffinityMask
svc : `0x0E`

Signature: `Result SetThreadAffinityMask(Handle thread, u8* affinitymask, s32 processorcount);`

#### GetThreadIdealProcessor
svc : `0x0F`

Signature: `Result GetThreadIdealProcessor(s32* processorid, Handle thread);`

#### SetThreadIdealProcessor
svc : `0x10`

#### APT:SetApplicationCpuTimeLimit

See APT:SetApplicationCpuTimeLimit.

You are not able to use the system core (core1) by default. You have to first assign the amount of time dedicated to the system. The value is in percent, the higher it is, the more the system will be available for your application.

For example if you set this value to 25%, it means that your application will be able to use 25% of the system core at most, even if you never issue system calls.

If you set the value to a non-zero value, you will not be able to set it back to 0%. Keep in mind that if your application is heavily dependant on the system, setting a high value for your application might yield poorer performance than if you had set a low value.

#### APT:GetApplicationCpuTimeLimit

See APT:GetApplicationCpuTimeLimit.

### Debug

- GetThreadList
- GetDebugThreadContext
- SetDebugThreadContext
- GetDebugThreadParam

### Synchronization

Synchronization can be performed via WaitSynchronization on any handles deriving from KSynchronizationObject. The semantic meaning of the call depends on the particular object type referred to by the given handle:

- KClientPort: Wakes if max sessions not reached (free session available)
- KClientSession: Always false?
- KDebug: Waits until a debug event is signaled (the user should then use svcGetProcessDebugEvent to get the debug event info)
- KDmaObject: ???
- KEvent: Waits until the event is signaled
- KMutex: Acquires a lock on the mutex (blocks until this succeeds)
- KProcess: Waits until the process exits/is terminated
- KSemaphore: This consumes a value from the semaphore count, if possible, otherwise continues to wait
- KServerPort: Waits for a new client connection, upon which svcAcceptSession is ready to be called
- KServerSession: Waits for an IPC command to be submitted to the server process
- KThread: Waits until the thread terminates
- KTimer: Wakes when timer activates (this also clears the timer if it is oneshot)

Most synchronization systems seem to have both a "normal" and "light-weight" version.

### Mutex

For Kernel implementation details, see KMutex.

- CreateMutex: /!\ It seems that the mutex will not be available once the thread that created it is destroyed
- ReleaseMutex

### Semaphore

(No further details in source.)

### Event

(No further details in source.)

### Address Arbiters

Address arbiters are a low-level primitive to implement synchronization based on a counter stored at some user-specified virtual memory address. Address arbiters are used to put the current thread to sleep until the counter is signaled. Both of these tasks are implemented in ArbitrateAddress.

Address arbiters are implemented by KAddressArbiter.

#### CreateAddressArbiter

`Result CreateAddressArbiter(Handle* arbiter)`

Creates an address arbiter handle for use with ArbitrateAddress.

#### ArbitrateAddress

`Result ArbitrateAddress(Handle arbiter, u32 addr, ArbitrationType type, s32 value, s64 nanoseconds)`

If type is SIGNAL, the ArbitrateAddress call will resume up to value of the threads waiting on addr using an arbiter, starting with the highest-priority threads. If value is negative, all of these threads are released. nanoseconds remains unused in this mode.

The other modes are used to (conditionally) put the current thread to sleep based on the memory word at virtual address addr until another thread signals that address using ArbitrateAddress with the type SIGNAL. WAIT_IF_LESS_THAN will put the current thread to sleep if that word is smaller than value. DECREMENT_AND_WAIT_IF_LESS_THAN will furthermore decrement the memory value before the comparison. WAIT_IF_LESS_THAN_TIMEOUT and DECREMENT_AND_WAIT_IF_LESS_THAN_TIMEOUT will do the same as their counterparts, but will have thread execution resume if nanoseconds nanoseconds pass without addr being signaled.

#### enum ArbitrationType

| Address arbitration type | Value |
|---|---|
| SIGNAL | 0 |
| WAIT_IF_LESS_THAN | 1 |
| DECREMENT_AND_WAIT_IF_LESS_THAN | 2 |
| WAIT_IF_LESS_THAN_TIMEOUT | 3 |
| DECREMENT_AND_WAIT_IF_LESS_THAN_TIMEOUT | 4 |

## Memory Management

### Types and structures

### enum MemoryOperation

| Memory operation | Id |
|---|---|
| FREE | 1 |
| RESERVE | 2 |
| COMMIT | 3 |
| MAP | 4 |
| UNMAP | 5 |
| PROTECT | 6 |
| REGION APP | `0x100` |
| REGION SYSTEM | `0x200` |
| REGION BASE | `0x300` |
| LINEAR | `0x10000` |

The LINEAR memory-operation indicates that the mapped physical address is always MappedVAddr+`0x0C000000`, thus this memory can be used for hardware devices' DMA (such as the GPU). Addr0+size for this must be within the `0x14000000`-`0x1C000000` range when Addr0 is non-zero (Addr1 must be zero), Addr0 isn't actually used by svcControlMemory for mapping memory: Addr0 is not used by the kernel after doing address-range checks. The kernel determines what physical-address to use by allocating memory from FCRAM (about the same way as other memory), which is then used to determine the virtual-address.

`8.0.0-18` added a new memory mapping (`0x30000000`-`0x38000000`) for LINEAR memory, this replaces the original mapping for newer titles. The kernel uses the new mapping when the process memory-region is BASE, or when the process kernel-release-version field is `>=0x022c` (2.44 / system-version `8.0.0-18`).

The input mem-region value for svcControlMemory is only used (when non-zero) when the PID is value 1, for the FIRM ARM11 "loader" module.

### enum MemoryPermission

| Memory permission | Id |
|---|---|
| NONE | 0 |
| R | 1 |
| W (Invalid, see below) | 2 |
| RW | 3 |
| X | 4 |
| RX | 5 |
| WX | 6 |
| RWX | 7 |
| DONTCARE | `0x10000000` |

Specifying write-permission without read-permission is invalid, it's handled the same way as if the RW bits were not set (ARM11-MPCore doesn't support write-only memory permissions).

### enum MemoryState

| Memory state flags | Value |
|---|---|
| FREE | 0 |
| RESERVED | 1 |
| IO | 2 |
| STATIC | 3 |
| CODE | 4 |
| PRIVATE | 5 |
| SHARED | 6 |
| CONTINUOUS | 7 |
| ALIASED | 8 |
| ALIAS | 9 |
| ALIAS CODE | 10 |
| LOCKED | 11 |

### struct MemoryInfo

| Type | Field |
|---|---|
| u32 | Base process virtual address |
| u32 | Size |
| u32 | Permission |
| enum MemoryState | State |

### enum PageFlags

| Page flags | Bit |
|---|---|
| LOCKED | 0 |
| CHANGED | 1 |

### struct PageInfo

| Type | Field |
|---|---|
| PageFlags (u32) | Flags |

### Memory Mapping

ControlMemory and MapMemoryBlock can be used to map memory pages, these two SVCs only support mapping execute-never R/W pages. The input permissions parameter for these SVCs must therefore be `<=3`, where value zero is used when un-mapping memory. Furthermore it appears that only regular heap pages can be mirrored (it won't work for TLS, stack, .data, .text, for example).

Bitmask `0xF00` for ControlMemory parameter MemoryType is the memory-type, when this is zero the memory-type is loaded from the kernel flags stored in the exheader ARM11 kernel descriptors, for the process using the SVC.

ControlMemory parameter MemoryType with value `0x10003` is used for mapping the GSP heap. The low 8-bits are the type: 1 is for un-mapping memory, 3 for mapping memory. Type4 is used to mirror the RW memory at Addr1, to Addr0. Type4 will return an error if Addr1 is located in read-only memory. Addr1 is not used for type1 and type3.

The ARM11 kernel does not allow processes to create shared memory blocks via svcCreateMemoryBlock, when the process memorytype (from the kernel flags stored in the exheader kernel descriptor) is the application memorytype, and when addr=0. When the memorytype is not the application memorytype and addr=0, the kernel allocates new memory for the calling process and turns it into a shared memory block. When addr is non-zero, it must be located in memory which is already mapped. Furthermore, it appears that only regular heap pages (allocated using svcControlMemory op=COMMIT) are accepted as valid addrs. The addr(+size) must be `>=0x00100000` and `<0x14000000`.

ControlProcessMemory maps memory in the specified process, this is the only SVC which allows mapping executable memory. Format of the permissions field for memory mapping SVCs: bit0=R, bit1=W, bit2=X. Type6 sets the Addr0 memory permissions to the input permissions, for already mapped memory. Type is the MemoryOperation enum, without the memory-type/memory-region. ControlProcessMemory only supports type4, type5, and type6. ControlProcessMemory does not support using the current KProcess handle alias.

Note that with the MAP MemoryOperation, the kernel will refuse to MAP memory for the specified addr1, when addr1 was already used with another MAP operation as addr1. The kernel also doesn't allow memory to be freed via the FREE MemoryOperation, when other virtual-memory is mapped to this same memory (when the MAP MemoryOperation was used with this memory with addr1). With the MAP MemoryOperation, the memory permissions for the original buffer are also set to no-access.

MapProcessMemory(Handle process, u32 destAddr, u32 limit) maps memory from the given process into the current process. This memory is mapped with permissions RW-, regardless of the permissions for the memory under the specified process. First min(limit, `0x3F00000`) bytes are mapped starting from `0x00100000` in the source process to destAddr in the current process. Then min(limit - `0x7F00000`, `0x6000000`) bytes (if more than 0) are mapped from `0x08000000` in the source process to destAddr + `0x7F00000` in the current process. Another way to view this is that it is overlaying the two ranges [`0x0010_0000`; `0x0400_0000`] and [`0x0800_0000`; `0x0E00_0000`] from the source process onto [destAddr - `0x100000`; destAddr + limit] in the current process, truncating whatever part of the mapping that doesn't fit. This system call is used by RO Services to map the program's code and heap into ro. Memory mapped by MapProcessMemory is unmapped by UnmapProcessMemory.

### How The Kernel Allocates And Tracks Memory

FCRAM (128MiB for O3DS, or 256MiB for N3DS) is divided into three regions: APPLICATION, SYSTEM and BASE. A program is allowed to allocate memory in one of the three regions. (For example games are always in the APPLICATION region.) Inside one region, there are two kinds of memory that can be allocated: (regular) heap and linear heap.

(REGULAR) heap is allocated starting from the end of the memory region, and growing down. They are mostly for application private use, and sometimes for software-based memory sharing (with other process using KSharedMemory, for example). They can be mapped to anywhere inside `0x08000000`~`0x10000000` virtual memory range upon application request. When the application requests for a block of heap, the block is not guaranteed continuous in FCRAM and the location is not specified either.

Linear heap is allocated starting from the beginning of the memory region, and growing up. They are mostly for hardware-based memory sharing (with GPU, DMA etc.), but can also be used privately as well. They can be mapped to the linear heap virtual memory region (`0x14000000`+ or `0x30000000`+, depending on game's kernel version). When the application requests for a linear heap block, the block is always continuous in FCRAM, and the difference between physical address and virtual address is always a constant. Therefore it gives virtual to physical address convertibility, which enables communication with other hardware.

Each region in the kernel is managed by a dedicated KPageHeap object, which tracks free memory blocks. Each free block is represented with a KPageHeapBlock structure stored in FCRAM that stores the size of the free region and links to adjacent blocks. When a chunk of memory is allocated from the heap, the block is removed from the linked list and the region is cleared, erasing the header. On initialization a free block is inserted that covers the entire region.

### KPageHeapBlock

Size: `0xC`-bytes(?) pre-v11.0, `0x18`-bytes starting with v11.0.

| Offset | Type | Description |
|---|---|---|
| `0x0` | u32 | Size in pages |
| `0x4` | KPageHeapBlock* | Next |
| `0x8` | KPageHeapBlock* | Prev |
| `0xC` | KPageHeapBlock* | Pointer to the current memchunk. Added with v11.0? |
| `0x10` | u32 | Nonce, doesn't seem to be read at all except during MAC calculation. Added with v11.0. Used with the new heap security feature. A kernel state field is copied to this field before calculating the MAC. Once done, that kernel state field is subtracted by the value of the calculated MAC stored below. Since this kernel state field is initially `0x0`, this field for the FCRAM APPLICATION+0 KPageHeapBlock during kernel boot is set to `0x0`. |
| `0x14` | u32 | MAC calculated over rest of struct. Added with v11.0. Used with the new heap security feature. |

### KPageHeap

Size: `0x10`-bytes pre-11.0.0-X, `0x20`-bytes starting with 11.0.0-X.

| Offset | Type | Description |
|---|---|---|
| `0x0` | KPageHeapBlock* | First |
| `0x4` | KPageHeapBlock* | Last |
| `0x8` | u32 | Region start |
| `0xC` | u32 | Region size |
| `0x10` | `0x10`-byte block. | This is the "key" used with the kernel heap MAC implemented with 11.0.0-X. |

The KPageHeap objects are owned by the KMemoryManager. This object acts as a light wrapper that abstracts allocations and freeing of memory from the heaps and handles page reference tracking.

### KMemoryManager

Size: `0x50`-bytes pre-11.0.0-X, `0x80`-bytes starting with 11.0.0-X.

`X = KPageHeap_size*3.`

| Offset | Type | Description |
|---|---|---|
| `0x0` | KPageHeap | KPageHeap for app memory |
| KPageHeap_size*1 | KPageHeap | KPageHeap for sys memory |
| KPageHeap_size*2 | KPageHeap | KPageHeap for base memory |
| X + `0x0` | KMemoryManager* | Ptr to start of FCRAM region descriptor |
| X + `0x4` | u32 | FCRAM start |
| X + `0x8` | u32 | FCRAM size in pages |
| X + `0xC` | u32* | Pointer to FCRAM memory used for page reference tracking. Each u32 represents a page. |
| X + `0x10` | u32 | Count of physical FCRAM used by the kernel, in bytes. (used by svcGetSystemInfo) |
| X + `0x14` | u32 | ? |
| X + `0x18` | KLightMutex | Mutex used for thread synchronization during memory (de)allocation from the heaps. |

### Kernel Region Descriptor

(No further details in source.)

## ARM11 Interrupts

### Interrupts

Interrupt priority is 0-0xF. A priority of 0xF means that the interrupt is disabled.

### Private Interrupts

Each CPU core has 32 software interrupts that are private and belong to that core. These interrupts are numbers 0-`0x1F` for each core. The hardware interrupts are not core-specific and start at interrupt ID `0x20`.

| IRQ | Listener | Description |
|---|---|---|
| 0 | | MPCore software-interrupt. Used by Kernel11 to sync cores in crt0. |
| `0x1`-`0x3` | | MPCore software-interrupt. Used by Boot11 and Kernel11 to kickstart Core1/2/3, and by Kernel11 to sync cores in crt0. |
| `0x4` | Kernel | MPCore software-interrupt. Used to manage the performance counter. Also used by Kernel11 during crt0 to sync up. |
| `0x5` | Kernel | MPCore software-interrupt. Does apparently nothing. |
| `0x6` | Kernel | MPCore software-interrupt. Extensively used by KernelSetState (and contains most of the actual code of the latter). |
| `0x7` | Kernel | MPCore software-interrupt. See KCacheMaintenanceInterruptEvent |
| `0x8` | Kernel | MPCore software-interrupt. Used for scheduling. |
| `0x9` | Kernel | MPCore software-interrupt. Used when handling exceptions that require termination of a thread or a process, and in some cases by svcSetDebugThreadContext, to store VFP registers in the thread's register storage. |
| `0xA` | Kernel | TLB operations interrupt, see KTLBOperationsInterruptEvent |
| `0xB`-`0xE` | | MPCore software-interrupt. Not configured. |
| `0xF` | dmnt/debugger | MPCore software-interrupt. Used to abstract FIQ (debug). This interrupt is never sent to core2 nor core3 on N3DS. |
| `0x1D` | Kernel | MPCore timer. |
| `0x1E` | Kernel | MPCore watchdog - set when the watchdog counter reaches 0 in timer mode, causes interrupt 30 to set as pending. Only set on core 1 as core 1's timer is used for everything. |

### Hardware Interrupts

There are `0x60` hardware interrupts starting at `0x20` and continuing up to `0x7F`. These are not private and are accessible from any core.

| IRQ | Listener | Description |
|---|---|---|
| `0x24` | ? | SPI bus 2 interrupt status update |
| `0x28` | gsp, TwlBg | PSC0 |
| `0x29` | gsp, TwlBg | PSC1 |
| `0x2A` | gsp, TwlBg | PDC0 (Top screen VBlank0, HBlank0) |
| `0x2B` | gsp, TwlBg | PDC1 (Bottom screen VBlank1, HBlank1) |
| `0x2C` | gsp, TwlBg | PPF |
| `0x2D` | gsp, TwlBg | P3D |
| `0x30`-`0x38` | Kernel | Old CDMA Event 0..8 (9 separate IRQ lines) |
| `0x39` | Kernel | Old CDMA Faulting (eg. CCR=0, or event>15) |
| `0x3A` | Kernel | New CDMA Event 0..31 (shared IRQ line) |
| `0x3B` | Kernel | New CDMA Faulting (eg. CCR=0) |
| `0x40` | nwm | WIFI SDIO Controller @ `0x10122000` |
| `0x41` | nwm | WIFI SDIO Controller IRQ pin @ `0x10122000` |
| `0x42` | nwm_dev? | Debug WIFI SDIO Controller @ `0x10100000` ? |
| `0x43` | nwm_dev? | Debug WIFI SDIO Controller @ `0x10100000` ? |
| `0x44` | ? | NTRCARD (maybe?) |
| `0x45` | mvd (New3DS) | L2B_0 (First RGB-to-RGBA Converter) |
| `0x46` | mvd (New3DS) | L2B_1 (Second RGB-to-RGBA Converter) |
| `0x48` | camera | Camera Bus 0 (DSi cameras) |
| `0x49` | camera | Camera Bus 1 (left-eye) |
| `0x4A` | dsp | General interrupt from DSP, including semaphore and command/reply registers status change |
| `0x4B` | camera | Y2R Conversion Finished |
| `0x4C` | TwlBg | LGYFB_0 Legacy GBA/NDS Video |
| `0x4D` | TwlBg | LGYFB_1 Legacy GBA/NDS Video |
| `0x4E` | mvd (New3DS) | Y2R2 End Event |
| `0x4F` | mvd (New3DS) | MVD general interrupt? |
| `0x50` | pxi, TwlBg | Sync (bit 29 from Arm9's PXI_SYNC) |
| `0x51` | pxi, TwlBg | Sync 2 (bit 30 from Arm9's PXI_SYNC) |
| `0x52` | pxi, TwlBg | Send Fifo Empty |
| `0x53` | pxi, TwlBg | Receive Fifo Not Empty |
| `0x54` | i2c, TwlBg | I2C Bus0 work done |
| `0x55` | i2c, TwlBg | I2C Bus1 work done |
| `0x56` | spi, TwlBg | SPI bus 3 interrupt status update |
| `0x57` | spi, TwlBg | SPI bus 1 interrupt status update |
| `0x58` | Kernel | PDN (wake event or SoC mode changed) |
| `0x59` | TwlBg | PDN Legacy Sleep |
| `0x5A` | mic | General microphone interrupt (?) |
| `0x5B` | - | HID_PAD_CNT |
| `0x5C` | i2c, TwlBg | I2C Bus2 work done |
| `0x5F` | mp | DS WiFi registers |
| `0x60` | gpio, TwlBg | Shell opened (GPIO1_2 falling edge) |
| `0x62` | gpio, TwlBg | Shell closed (GPIO1_2 rising edge) |
| `0x63` | gpio, TwlBg | Touch Screen pressed (GPIO1_1 falling edge) |
| `0x64` | gpio, TwlBg | Headphones inserted (GPIO2_0) |
| `0x66` | gpio, TwlBg | TWL depop circuit (GPIO2_1) |
| `0x68` | gpio, TwlBg | C-stick interrupt (GPIO3_0) |
| `0x69` | gpio, TwlBg | IrDA interrupt (active-low) (GPIO3_1) |
| `0x6A` | gpio, TwlBg | Gyro interrupt (GPIO3_2) |
| `0x6B` | gpio, TwlBg | C-stick "stop" (output) (GPIO3_3) |
| `0x6C` | gpio, TwlBg | IrDA TX-RC (output) (GPIO3_4) |
| `0x6D` | gpio, TwlBg | IrDA RXD (GPIO3_5) |
| `0x6E` | gpio, TwlBg | NFC output1 (?) (GPIO3_6) |
| `0x6F` | gpio, TwlBg | NFC output2 (?) (GPIO3_7) |
| `0x70` | gpio, TwlBg | Headphones button/half-inserted (active-low) (GPIO3_8) |
| `0x71` | gpio, TwlBg | MCU interrupt (GPIO3_9) |
| `0x72` | gpio, TwlBg | NFC interrupt (?) (GPIO3_10) |
| `0x73` | TwlBg | QTM output (?) (GPIO3_11) |
| `0x74` | ? | Gamecard related |
| `0x75` | ? | Gamecard inserted |
| `0x76` | - | L2C |
| `0x78` to `0x7B` | Kernel | Core 0-3 Performance monitor counter (any) overflow |
| `0x7A` to `0x82` (PDN_MPCORE_CFG bit2 set) or `0x7C` to `0x84` (bit2 clear) | Kernel | Other PMU interrupts (line may not exist at all) |

(interrupts from `0x80` and up can't be mapped in available builds of the kernel)

There are 2 tables in the Arm11 kernel: the first has 32 * 2 (or 32 * 4) 8-byte entries. This table is for the private interrupts that belong to each core. The data for each interrupt can be found by doing `table_base + (core_num * 0x100) + (intr_num * 8)`. The second table is for public hardware interrupts and the data for each interrupt can be retrieved by doing `table_base + (intr_num * 8)`.

### Interrupt Configuration (ARM11 kernel)

The Arm11 kernel configures interrupts the following way (it seems the GPIO IRQ layout doesn't match released 3DS models):

| Interrupt | Triggering | Mapping |
|---|---|---|
| `0x00` to `0x1F` | edge-triggered | N-N |
| `0x20` | level-sensitive | 1-N |
| `0x21` | level-sensitive | 1-N |
| `0x22` | level-sensitive | 1-N |
| `0x23` | level-sensitive | 1-N |
| `0x24` | edge-triggered | 1-N |
| `0x25` | level-sensitive | 1-N |
| `0x28` | level-sensitive | 1-N |
| `0x29` | level-sensitive | 1-N |
| `0x2a` | level-sensitive | 1-N |
| `0x2b` | level-sensitive | 1-N |
| `0x2c` | level-sensitive | 1-N |
| `0x2d` | level-sensitive | 1-N |
| `0x30` | level-sensitive | 1-N |
| `0x31` | level-sensitive | 1-N |
| `0x32` | level-sensitive | 1-N |
| `0x33` | level-sensitive | 1-N |
| `0x34` | level-sensitive | 1-N |
| `0x35` | level-sensitive | 1-N |
| `0x36` | level-sensitive | 1-N |
| `0x37` | level-sensitive | 1-N |
| `0x38` | level-sensitive | 1-N |
| `0x39` | level-sensitive | 1-N |
| `0x3a` | level-sensitive | 1-N |
| `0x3b` | level-sensitive | 1-N |
| `0x40` | edge-triggered | 1-N |
| `0x41` | edge-triggered | 1-N |
| `0x42` | edge-triggered | 1-N |
| `0x43` | edge-triggered | 1-N |
| `0x44` | edge-triggered | 1-N |
| `0x45` | edge-triggered | 1-N |
| `0x46` | edge-triggered | 1-N |
| `0x48` | edge-triggered | 1-N |
| `0x49` | edge-triggered | 1-N |
| `0x4a` | edge-triggered | 1-N |
| `0x4b` | edge-triggered | 1-N |
| `0x4c` | edge-triggered | 1-N |
| `0x4d` | edge-triggered | 1-N |
| `0x4e` | edge-triggered | 1-N |
| `0x4f` | level-sensitive | 1-N |
| `0x50` | edge-triggered | 1-N |
| `0x51` | edge-triggered | 1-N |
| `0x52` | edge-triggered | 1-N |
| `0x53` | edge-triggered | 1-N |
| `0x54` | edge-triggered | 1-N |
| `0x55` | edge-triggered | 1-N |
| `0x56` | edge-triggered | 1-N |
| `0x57` | edge-triggered | 1-N |
| `0x58` | level-sensitive | 1-N |
| `0x59` | edge-triggered | 1-N |
| `0x5a` | edge-triggered | 1-N |
| `0x5b` | edge-triggered | 1-N |
| `0x5f` | edge-triggered | 1-N |
| `0x60` | edge-triggered | 1-N |
| `0x61` | edge-triggered | 1-N |
| `0x64` | edge-triggered | 1-N |
| `0x65` | edge-triggered | 1-N |
| `0x66` | edge-triggered | 1-N |
| `0x68` | edge-triggered | 1-N |
| `0x69` | edge-triggered | 1-N |
| `0x6a` | edge-triggered | 1-N |
| `0x6b` | edge-triggered | 1-N |
| `0x6c` | edge-triggered | 1-N |
| `0x6d` | edge-triggered | 1-N |
| `0x6e` | edge-triggered | 1-N |
| `0x6f` | edge-triggered | 1-N |
| `0x70` | edge-triggered | 1-N |
| `0x71` | edge-triggered | 1-N |
| `0x72` | edge-triggered | 1-N |
| `0x73` | edge-triggered | 1-N |
| `0x74` | edge-triggered | 1-N |
| `0x75` | edge-triggered | 1-N |
| `0x76` | level-sensitive | 1-N |
| `0x77` | level-sensitive | 1-N |
| `0x78` | edge-triggered | 1-N |
| `0x79` | level-sensitive | 1-N |
| `0x7a` | level-sensitive | 1-N |
| `0x7b` | level-sensitive | 1-N |
| `0x7c` | level-sensitive | 1-N |
| `0x7d` | level-sensitive | 1-N |

### InterruptData

| Offset | Type | Description |
|---|---|---|
| `0x0` | KBaseInterruptEvent * | Pointer to the KBaseInterruptEvent object for this interrupt |
| `0x4` | u8 | Interrupt will be disabled by the IRQ handler as soon as it is acknowledged. Ignored for FIQ: the FIQ handler always sets bit2 of PDN_FIQ_CNT |
| `0x5` | u8 | Interrupt is disabled |
| `0x6` | u8 | Interrupt priority |
| `0x7` | u8 | Unused, alignment |

### Interrupt Table (New3DS)

(`0xFFF318F4` in 10.3)

| Offset | Type | Description |
|---|---|---|
| `0x0` | InterruptData[224] | Data for all hardware and software interrupts |
| `0x700` | KObjectMutex | Mutex |

## Thread Local Storage

Each thread is given a `0x200`-byte thread-local-storage block by the kernel. It is used during IPC communications. Each KProcess has a linked list of KThreadLocalPage objects and each object has a pointer to a page (`0x1000` bytes) of FCRAM, which is used for up to 8 thread-local-storage blocks. The KThreadLocalPage is used to track which thread-local-storage blocks are used so it can allocate new ones as new threads are created.

A pointer to the thread-local-storage can be read using the ARM instruction:

```
mrc        15, 0, rX, cr13, cr0, 3
```

Every application has RW access to its thread-local-storage.

The kernel requires the application to put IPC parameters and IPC static buffers inside the thread-local-storage:

| Offset | Size | Description |
|---|---|---|
| `0x00` | `0x40` | Undefined, can be used by application for any purpose |
| `0x40` | `0x04` | Exception handler return address |
| `0x44` | `0x04` | Exception handler SP control (1 = use aligned SP, other = use arbitrary memory, must be mapped & RW) |
| `0x48` | `0x04` | Exception handler context control (0 = use SP control memory, 1 = use aligned SP, other = use arbitrary memory, must be mapped & RW) |
| `0x4C` | `0x34` | Undefined |
| `0x80` | `0x100` | IPC command with parameters |
| `0x180` | `0x80` | IPC static buffers: 16 pairs of a static buffer translation descriptor (specifying the buffer size) and a buffer pointer |

## Kernel

The kernel is the core of the operating system(s) running on the ARM9 and ARM11 CPUs. Among other things, it is responsible for memory management, access control, and process scheduling. It furthermore provides userland applications with fundamental functionality like memory allocation, multithreading, and interprocess communication.

The kernel is part of the system firmware and as such is initialized during the boot procedure.

The functionality provided by the kernel to userland applications is exposed via supervisor calls. Internally, the implementation of this ABI uses an object-oriented hierarchy of objects.

Low-level system information is exposed by the kernel via mapping the Configuration Memory page in all processes.

### Scheduler

Little is known about the scheduler behavior of the 3DS kernel.

Threads on the ARM11 appcore seem to use cooperative multithreading, i.e. the only way for a CPU to be assigned to another thread is by invoking a system call. Most system calls trigger the scheduler, although some of them only conditionally do.

Threads on the ARM11 syscore have been hypothesized to use preemptive multithreading, but this is unconfirmed so far.

It is unknown how the ARM9 CPU core and the two remaining New3DS ARM11 cores are scheduled.

## IRQ Registers

### Registers

| Old3DS | Name | Address | Width | Used by |
|---|---|---|---|---|
| Yes | IRQ_IE | `0x10001000` | 4 | Boot9, Kernel9 |
| Yes | IRQ_IF | `0x10001004` | 4 | Boot9, Kernel9 |

### IRQ_IE

Bitfield with enabled interrupts. See below for the IRQ<->bit mapping.

### IRQ_IF

Bitfield with pending interrupts. See below for the IRQ<->bit mapping.

Returns the pending interrupt bits on read, clears them on write (writing 0-bits has no effect).

### Interrupts

| IRQ bit | Description |
|---|---|
| 0 | DMAC_1_0 |
| 1 | DMAC_1_1 |
| 2 | DMAC_1_2 |
| 3 | DMAC_1_3 |
| 4 | DMAC_1_4 |
| 5 | DMAC_1_5 |
| 6 | DMAC_1_6 |
| 7 | DMAC_1_7 |
| 8 | TIMER_0 |
| 9 | TIMER_1 |
| 10 | TIMER_2 |
| 11 | TIMER_3 |
| 12 | PXI_SYNC |
| 13 | PXI_NOT_FULL |
| 14 | PXI_NOT_EMPTY |
| 15 | AES |
| 16 | SDIO_1 |
| 17 | SDIO_1_ASYNC |
| 18 | SDIO_3 |
| 19 | SDIO_3_ASYNC |
| 20 | DEBUG_RECV |
| 21 | DEBUG_SEND |
| 22 | RSA |
| 23 | CTR_CARD_1 |
| 24 | CTR_CARD_2 |
| 25 | CGC |
| 26 | CGC_DET |
| 27 | DS_CARD |
| 28 | DMAC_2 |
| 29 | DMAC_2_ABORT |

## TIMER Registers

There are 4 timers. These timers run at a frequency of 67,027,964.0 ± 2-32 Hz (i.e. exactly half the ARM9 clock frequency).

### Registers

| Old3DS | Name | Address | Width | Used by |
|---|---|---|---|---|
| Yes | TIMER_VAL(n) | `0x10003000 + 4*n` | 2 | Boot9, Kernel9 |
| Yes | TIMER_CNT(n) | `0x10003002 + 4*n` | 2 | Boot9, Kernel9 |

### TIMER_VAL

Writing to TIMER_VAL loads a starting value for one of the 4 timers, while reading it will show the current timer value.

### TIMER_CNT

| Bit | Description |
|---|---|
| 1-0 | Prescaler select (0=F/1, 1=F/64, 2=F/256, 3=F/1024) |
| 2 | Count-up (0=Disabled, 1=Enabled) |
| 5-3 | Not used |
| 6 | IRQ enable (0=Disabled, 1=IRQ on timer value overflow) |
| 7 | Start/Stop (0=Stop, 1=Start) |

### Count-up

When count-up is enabled, the timer value will increase every time the previous timer overflows.

## Sysmodules

The source page is only a redirect: `#REDIRECT Title_list#00040130_-_System_Modules` (no kernel content on this page).