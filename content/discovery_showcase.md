## Why I changed projects

My first idea was a motorized laptop stand that I could adjust with an Arduino. I liked the idea of building something I would actually use. Once I looked into it, though, there was more mechanical work involved than I was ready for. The stand would have to support a laptop and move it reliably. I decided to scale the project down and spend more time learning the Arduino and circuit basics.

I switched to a pedestrian crossing system using an Arduino Uno R3, three LEDs, and a pushbutton. The plan is for blue to represent normal traffic flow. Pressing the button starts a two-second yellow light, followed by five seconds of red for the crossing period, then blue again. I used blue because that was the LED I had available, and I left out the buzzer.

## From Tinkercad to the breadboard

I started with an Arduino traffic-signal example credited to Noah Lord and used Tinkercad to work on the circuit and code. Being able to see the connections in the simulation helped while I was learning how the breadboard was organized. I then put together the physical setup with the Arduino, LEDs, resistors, button, and jumper wires.

The pin numbers were something I had to keep checking. A wire connected to one digital pin would not do what I expected if the code was controlling another. I also had to trace the path through the LED and resistor back to ground. Looking at the circuit that way made more sense than just checking whether the wires looked like they were in the right places.

## Getting the lights to work

At first, I had trouble getting the LEDs to turn on. I had to go back over which breadboard holes were connected, the direction of the LEDs, and the ground connections. I learned to pay attention to LED polarity and to use a resistor to limit the current through each LED.

There were code problems too. In Tinkercad, I ended up with duplicate `setup()` and `loop()` functions, which caused compilation errors. I had to sort that out before I could test what the lights were doing. Trying individual LEDs and the Arduino's built-in LED gave me smaller things to check while I worked through the setup.

The frustrating part was that a problem could be in either place. Correcting the program would not fix a wire connected to the wrong pin. I got more comfortable checking one part before changing several things at once.

## What I learned

This was practice with circuit prototyping and introductory Arduino C++. The pushbutton helped me understand digital inputs, while controlling the LEDs gave me a way to see what the output instructions were doing.

I also started learning about finite state machines. For this circuit, the program needs to keep track of the current light and decide when to change it. Breaking that into blue, yellow, and red states made the sequence easier to follow. Tinkercad gave me a place to test those ideas before checking the physical wiring.

## Where I am now

I now have a physical breadboard setup, shown in the photo below. The video records the LEDs changing through blue, yellow, and red and returning to blue during testing. My next checks are the light intervals and how the button behaves when another crossing is already underway.

I'd like to add a separate walk indicator and improve the button handling. Longer term, I still want to try projects with sensors and motors, including work related to robotics or automation. This build gave me a better sense of where to start. Before I take on a moving laptop stand, I want to be more comfortable testing each part of the circuit and understanding what the code is asking it to do.
