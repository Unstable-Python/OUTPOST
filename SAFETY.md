# OUTPOST Safety and Responsible Use

OUTPOST is an experimental project. This document is a baseline for responsible development, not legal advice or a substitute for equipment manuals, applicable regulations, or qualified engineering review.

## Radio authorization and operating rules

- Transmit only when properly authorized and only within the frequencies, emission types, power limits, and operating conditions allowed by that authorization.
- Amateur-radio privileges depend on the operator's license class and applicable rules. A selectable software profile does not grant privileges or verify a license.
- Receive-only monitoring rules vary by jurisdiction, service, content, recording, disclosure, and use. Users must determine what is lawful where they operate.
- Do not use OUTPOST to decrypt encrypted communications, bypass access controls, or interfere with licensed services.
- Frequency suggestions are informational only. They do not establish that a frequency is legal to use or that a signal can be received.

## Hardware transmit inhibit

A receive-only mode must not rely solely on a software toggle or hidden PTT button.

Design requirements:
- Provide a physical/electrical mechanism that inhibits the transmitter/PTT path.
- Default to transmit-disabled at boot and after reset or fault.
- Make the current transmit state obvious in the interface.
- Prevent software profiles from bypassing the hardware inhibit.
- Test the inhibit electrically and document the test procedure before enabling transmit operation.

## RF safety and equipment protection

- Keep transmitter, SDR receiver, and LoRa RF paths appropriately separated and filtered.
- Never feed transmitter output directly into the SDR receiver.
- Use an appropriate dummy load and suitable test equipment for controlled transmitter testing.
- Follow antenna, feedline, power, and RF exposure guidance for the equipment and operating environment.
- Stop testing if unexpected heating, interference, instability, or equipment damage occurs.

## Battery and charging safety

- Use a battery pack and charging/power-management design intended for the selected cell chemistry and configuration.
- Include appropriate battery protection and temperature monitoring.
- Do not bypass protection circuits or improvise cell wiring.
- Do not assume a 60 W USB-C PD input means the battery can safely accept 60 W.
- Validate charging temperatures, current limits, enclosure ventilation, and fault behavior before portable use.
- Do not use damaged, swollen, overheating, or otherwise suspect cells.

## Emergency-use limitations

OUTPOST must not be represented as a guaranteed emergency communications device. Radio coverage, propagation, power, antennas, infrastructure, GPS availability, weather reception, and mesh-node density can all limit operation. Users should maintain independent emergency plans and approved/reliable equipment appropriate to their needs.

## Data and privacy

Location, scan history, recordings, and messages may be sensitive. Minimize collection, provide clear user control, secure stored data where practical, and document retention/sharing behavior before adding network services.
