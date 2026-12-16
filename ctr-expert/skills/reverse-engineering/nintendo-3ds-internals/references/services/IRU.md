# IRU — IPC command reference (3dbrew)

Source: wiki-www.3dbrew.org dump 2026-01-27. 18 command pages, 10433 chars. Exact wiki text converted from wikitext (IPC templates expanded).


## Aliases / redirects

- IRU:SetRawIRState → IRU:SetSleepModeActive


## IRU::GetErrorStatus

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00100000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output |

# Output Values

| Value | Description |
|---|---|
| 0 | No error |
| 1 | I2C error during receive transfer |
| 2 | I2C error during send transfer |
| 3 | IR module time-out |
| 4 | Overrun error |
| 5 | Framing error |
| 6 | GPIO bit 0x80 not set |
| 7 | Transfer was interrupted by sleep |
| 8 | Misc. line error |

# Notes
If either of the I2C errors is triggered by one of the internal I2C operations failing, most subsequent calls to IR services will fail with error 0xF9610C02 until the system is rebooted.
The system entering sleep mode will cancel any running transfer, similar to calling IRU:WaitSendTransfer or IRU:WaitRecvTransfer.
Upon waking up, the error is set to 7 and the send or receive event is signalled, depending on which transfer, if any, was running.


## IRU:GetBitRate

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000A0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 value |

# Description
This gets the current bitrate value.


## IRU:GetIRLEDRecvState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000C0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u32 value |

# Description
This gets the current bit value received from IR, via GPIO (bitmask 0x20 from register 0x10147020). The GPIO value seems to be reset to zero when value 1 is returned, the GPIO value is updated the next time the IR hw checks for an IR signal.


## IRU:GetRecvFinishedEvent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000E0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Value 0 |
| 3 | Output event handle |

# Description
The event handle returned by this is signaled when a receive-transfer finishes, if IRU:WaitRecvTransfer wasn't used already.


## IRU:GetRecvTransferCount

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00070000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Current amount of newly received IR data. |

# Description
This command can only be used after using IRU:StartRecvTransfer, and before using IRU:WaitRecvTransfer / starting a new transfer. Otherwise, this returns error 0xC8810FEF.


## IRU:GetSendFinishedEvent

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000D0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Value 0 |
| 3 | Output event handle |

# Description
The event handle returned by this is signaled when a send-transfer finishes, if IRU:WaitSendTransfer wasn't used already.


## IRU:GetSendState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00080000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output |

# Description
When the state field is set the value which StartSendTransfer initially sets it to, this returns value 0(data-send in progress), otherwise this returns value 1.


## IRU:GetTransferState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000F0000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | u8 output |

# Output Values

| Value | Description |
|---|---|
| 1 | Ready |
| 2 | Data-send in progress |
| 3 | Data-receive in progress |

# Description
This returns the raw u8 state field checked by GetSendState.


## IRU:Initialize

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00010000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This does IRU initialization. This also calls the function for IRU:SetBitRate with input value 6.


## IRU:SetBitRate

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00090040] |
| 1 | u8 bitrate value |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Bitrate Values

| Value | Converted divisor value | Bits-per-second / description |
|---|---|---|
| 3 | 10 | 115200 |
| 4 | 12 | 96000 |
| 5 | 16 | 72000 |
| 6 | 24 | 48000 (This is the default for IRU) |
| 7 | 32 | 36000 |
| 8 | 48 | 24000 |
| 9 | 64 | 18000 |
| 10 | 96 | 12000 |
| 11 | 120 | 9600 |
| 12 | 192 | 6000 |
| 13 | 384 | 3000 |
| 14 | 20 | 57600 |
| 15 | 30 | 38400 |
| 16 | 60 | 19200 |
| 17 | 160 | 7200 |
| 18 | 240 | 4800 |

The bps listed above is from code in IR module which converts the input value into actual bps, that function is only used with delay code however.

The converted value is the following(from a datasheet): "16-bit divisor for generation of the baud clock in the baud rate generator". The baud/bit rate is calculated with the following, where clk is 1152000: bitrate = clk / divisor.

# Description
This sets the current bitrate. Error 0xE0E10FED is returned when the input value is outside of the above range. Error 0xF9610C02 is returned when the I2C code returns an error.


## IRU:SetIRLEDState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000B0040] |
| 1 | u32 value |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Value 1 enables the IR LED, while value 0 disables it. Note that the IR LED will automatically turn off after a certain amount of time if left on this way, however to turn it back on the state has to be set to value zero first. This is set via a GPIO service command, the GPIO module then does the following: it writes 0x10 to 0x10147020 (0x1EC47020 in process space) to enable the LED, and clears that bit to disable it.


## IRU:SetSleepModeActive

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00110040] |
| 1 | u8 value |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
Value 1 is the default, for the normal operation. Value 0 disables the IR-I2C register pokes which set/clear IOState bit0 and IER bit4(sleep-mode), which are done when starting data send/receive, and when finishing data send/receive. See IRU:SetSleepModeState.


## IRU:SetSleepModeState

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00120040] |
| 1 | u32 value |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
For input value 1, the I2C-IR IOState register bit0 is set to value 1, and sleep-mode is enabling by setting IER register bit4(same register pokes done when a data transfer ends). For input value 0, those register bits are set to value 0 instead of 1(same register pokes done when a data transfer starts). These register pokes are only done automatically for data-transfer start/end when the value for IRU:SetSleepModeActive is value 1.


## IRU:Shutdown

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00020000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |


## IRU:StartRecvTransfer

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x000500C2] |
| 1 | Total shared memory size |
| 2 | Size of data to receive |
| 3 | u8 Variable length flag |
| 4 | Value zero |
| 5 | Shared memory handle |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This starts an IR data-receive transfer, this command is non-blocking. The received data (when the receive transfer-count is non-zero) is written to sharedmemaddr + 0. The currently received transfer-count can be obtained via IRU:GetRecvTransferCount, unless cancelled using IRU:WaitRecvTransfer. 
Before another receive transfer can be started, IRU:WaitRecvTransfer needs to be called, otherwise error 0xE0210CCA is returned.
The shared memory size must be larger or equal to the input size and both have to be non-zero, otherwise error 0xE0E10FEC is returned.
The event handle returned by IRU:GetRecvFinishedEvent is signalled when the given amount of bytes has been received. 

If the variable length flag is set, the command instead continuously reads a variable amount of bytes. 
This treats the shared memory as a ring buffer with its length given by the receive size, overwriting bytes at the start of memory if more data is received.
The length returned by IRU:GetRecvTransferCount gives the total amount of bytes received, so determining the location of the most recently received bytes requires taking this wrapping behaviour into account.
Each time the IR module times out (it has not received any new signals for the time it would take to receive a number of bytes), the receive event is signalled.
The transfer only stops once it encounters a transfer error or it is cancelled using IRU:WaitRecvTransfer.

Both cases also signal the receive event if they stop because a transfer error has been encountered, but not when cancelled or shut down. The presence and type of a transfer error can be queried using IRU::GetErrorStatus.


## IRU:StartSendTransfer

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00030042] |
| 1 | Data size |
| 2 | (Size<<4) \| 10 |
| 3 | Data Pointer |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | (Size<<4) \| 10 |
| 3 | Data Pointer |

# Description
This starts an IR send transfer, this command is non-blocking. The input size must be non-zero and <=0x800, otherwise error 0xE0E10FEC is returned.


## IRU:WaitRecvTransfer

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00060000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |
| 2 | Total amount of newly received data, loaded from the same field which IRU:GetRecvTransferCount uses. |

# Description
This command cancels the current data-receive transfer and waits for the Transfer State to be Ready before returning. The response includes the amount of data already written to the shared memory by the time the transfer is cancelled.
The event returned by GetRecvFinishedEvent will not be signalled when the transfer is cancelled this way.


## IRU:WaitSendTransfer

# Request

| Index Word | Description |
|---|---|
| 0 | Header code [0x00040000] |

# Response

| Index Word | Description |
|---|---|
| 0 | Header code |
| 1 | Result code |

# Description
This command cancels the current send-transfer and waits for the Transfer State to be Ready before returning. 
The event returned by GetSendFinishedEvent will not be signalled when the transfer is cancelled this way.
