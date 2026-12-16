# GPIO — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 4 command pages, 1796 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## GPIO:BindInterrupt

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090082] |
| 1 | u32, interrupt bitmask |
| 2 | s32, priority |
| 3 | Must be value 0x00000000, otherwise error 0xD9001830 |
| 4 | Handle syncObject |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This binds an interrupt in gpio-module's interrupt ACL to the specified syncObject (using svcBindInterrupt).

# Supported values

| Bitmask | Interrupt |
|---|---|
| 0x2 | 0x63 |
| 0x4 | 0x60 |
| 0x8 | 0x64 |
| 0x10 | 0x66 |
| 0x40 | 0x68 |
| 0x80 | 0x69 |
| 0x100 | 0x6A |
| 0x200 | 0x6B |
| 0x400 | 0x6C |
| 0x800 | 0x6D |
| 0x1000 | 0x6E |
| 0x2000 | 0x6F |
| 0x4000 | 0x70 |
| 0x8000 | 0x71 |
| 0x10000 | 0x72 |
| 0x20000 | 0x73 |

See also ARM11 Interrupts.

# Interrupts bound by modules

| Module | Bound interrupts (bitmask) |
|---|---|
| codec | 0x8 |
| hid | 0x100 |
| ir | 0x40 |
| mcu | 0x8000 |

See GPIO:BindInterrupt#Supported_values for the bitmask <-> IRQ number correspondence table.


## GPIO:GetGPIOData

# Request

- Header code [0x00070040]
- u32 gpio_bitmask

# Response

- Header code
- Result code
- Output u32 data

# Description
Reads GPIO data, see here.


## GPIO:SetGPIOData

# Request

- Header code [0x00080080]
- u32 data
- u32 gpio_bitmask

# Response

- Header code
- Result code

# Description
Same as GPIO:GetGPIOData except this sets GPIO data. This also doesn't handle all of the GPIO bits, hence those bits are not writable with this.


## GPIO:UnbindInterrupt

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0xA0042] |
| 1 | u32, interrupt bitmask |
| 2 | Must be value 0x00000000, otherwise error 0xD9001830 |
| 3 | Handle syncObject |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

See also GPIO:BindInterrupt and ARM11 Interrupts.
