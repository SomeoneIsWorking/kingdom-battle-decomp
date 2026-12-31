# What the code asks of the processor

Counted over the text of update 1.9.589692, for running it as it is on another ARM64 processor.

| | `main` | `sdk` |
|---|---|---|
| x18 as an ordinary register | 13,563 | 6,907 |
| `svc` | 144 | 57 |
| `mrs` of `TPIDRRO_EL0` | | 54 |
| `mrs` of `CNTPCT_EL0` | | 34 |

- The compiler treated x18 as any other register, so a system that keeps x18 for itself, such as macOS, cannot run the code unchanged.
- **Floating-point mode**: `main+0xed3ff8` sets bit 24 of FPCR, which flushes tiny numbers to zero. A thread the console creates takes the mode of its
  creator, so worker threads flush too.
