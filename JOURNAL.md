---
title: "REAL coder's keyboard"
github: "https://github.com/mr-chen-rui/REAL-programmer-keyboard"
description: "A keyboard with only three buttons: 1, 0, and delete.\nDuring a hackathon I saw a fidget toy (it was just three buttons in a row, it couldn't actually type) and felt it would be really cool if it actually worked. Also, I felt compelled to make a \"REAL programmers code in BINARY\" joke."
created_at: "2026-12-12"
total_time: "5h 6m"
---

# December 13, 2026: Drew the basic wiring diagram
<!-- fabricate:entry 6185 -->

I am planning to use GPIO pins 17, 27, and 22 on the Raspberry Pi Zero to read the keys. The raspberry pi will send keyboard inputs to my computer, and all of the logic will be done on the raspberry pi. Also I don't really need a PCB for this.

Timelapse: https://lapse.hackclub.com/timelapse/iPL_76AJmgV4
Timelapse: https://lapse.hackclub.com/timelapse/mrm4rHCL1AAa

**Total time spent: 48m**

# December 14, 2026: Routed the PCB
<!-- fabricate:entry 6289 -->

Routed the PCB and stuck to two layers to minimize costs, also rounded the corners to make it feel better. IDK if i'll put screw holes on this one bc the raspberry pi already has screw holes.
This pcb has 8 multiplexed LEDs to display how many bits you have typed.

Timelapse: https://lapse.hackclub.com/timelapse/Je-J-dWE6Xb7

**Total time spent: 1h 18m**

# December 14, 2026 (entry 2): Designed the keycaps
<!-- fabricate:entry 6292 -->

Designed keycaps and case, and made a mockup pi. I am planning to 3D print those parts.

Timelapse: https://lapse.hackclub.com/timelapse/EOkAewyJpr9I

**Total time spent: 30m**

# December 14, 2026 (entry 3): Rerouted the PCB
<!-- fabricate:entry 6319 -->

I decided the PCB would look better and fit better if I made it fit like a shield, so I made it smaller and fit the LEDs into one row instead of two. Then I made sure to make the drill holes and the pins line up correctly and added some really nice silkscreens.

Timelapse: https://lapse.hackclub.com/timelapse/KdrYnaGIbgGh

**Total time spent: 1h**

# December 14, 2026 (entry 4): Made the case
<!-- fabricate:entry 6327 -->

Made the case in Onshape. I found out about the "Derived" tool! The case has holes for the m2.5 screws, and uses two 3D-printed spacers to hold the boards apart.

Timelapse: https://lapse.hackclub.com/timelapse/cubiIEsEbnrf

**Total time spent: 42m**

# December 15, 2026: Added a Hack Club logo
<!-- fabricate:entry 6387 -->

Hack Club logo on the front silkscreen, very prominently displayed

Timelapse: https://lapse.hackclub.com/timelapse/ZsGjk-9jUl8l

**Total time spent: 6m**

# December 15, 2026 (entry 2): Re-rerouted the PCB to accomodate larger LEDs
<!-- fabricate:entry 6420 -->

Had to redesign the pcb to accomodate larger 0603 (1608 metric) LEDs which are actually hand solderable.

Timelapse: https://lapse.hackclub.com/timelapse/3sSb39lAOQZ9

**Total time spent: 30m**

# December 30, 2026: Remade the PCB to use the internal pullups on the Pi instead
<!-- fabricate:entry 8545 -->

Instead of connecting the switches to 5V and GPIO (which could damage the Pi), I switched it to use the internal pullup resistors of the pi. I also figured out the required resistance of the resistors (47 ohms).

Timelapse: https://lapse.hackclub.com/timelapse/pakuOLsaZgbx

**Total time spent: 12m**
