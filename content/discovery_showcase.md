## Project overview

My Discovery Project is an Arduino pedestrian crossing system. I wanted to understand how a microcontroller reads an input and uses it to control something physical. The design uses an Arduino Uno R3, three LEDs, a pushbutton, resistors, and jumper wires. Blue represents normal traffic flow because I had a blue LED available instead of green. After a button press, the intended sequence is yellow for two seconds, red for five seconds to represent crossing, then blue again. My version has no buzzer.

## Original idea and change of scope

I originally planned a motorized adjustable laptop stand. As I looked into the design, I realized that supporting a laptop and moving it reliably would add mechanical work beyond the Arduino programming. With the time and experience I had, I needed a smaller project. The crossing system kept the input, output, and automation concepts I wanted to learn while giving me a circuit I could work through one component at a time.

## Design and development

I began by researching Arduino traffic signals and working from a pedestrian-crossing example credited to Noah Lord. I used Tinkercad Circuits to work on the connections and code before physical assembly. I had to learn which breadboard holes connect internally, how each LED connects through a resistor, and how the pushbutton connects to a digital input.

In the Arduino C++ code, I worked on matching pin assignments to the circuit. A finite state machine gave the program a way to track the current light. Each state defines which output is active and when to move to the next one. The button starts the change from normal traffic flow, and timing controls the remaining transitions.

## Challenges and troubleshooting

Getting an LED to light was harder than I expected. I had to check its polarity, the breadboard connections, and whether the wire reached the pin named in the code. I also learned why an LED needs a current-limiting resistor.

In Tinkercad, duplicate `setup()` and `loop()` functions caused compilation errors. I had to sort out the program structure before I could test the circuit. Testing individual LEDs and the Arduino's built-in LED helped me narrow down what to check next. Code that compiles still needs correct wiring. Troubleshooting meant checking both instead of assuming the problem was always in the program.

## ECE skills developed

This project gave me practice with circuit prototyping through breadboards, resistors, and jumper wires. Programming the Arduino helped me understand digital input/output. The button provides an input, and the LED pins are outputs controlled by the program.

The state machine made the sequence easier for me to follow because each light has a defined condition for changing. Tinkercad also let me work on circuit simulation and debugging before physical implementation. I started to understand hardware-software integration through the mistakes I encountered. A pin number in the code has to match an electrical connection for the system to behave as intended.

## Current progress

The project is still in progress. My saved files include a traffic-signal starting sketch and a separate built-in LED blink test. The starting sketch still contains green-light and buzzer logic, so adapting it to my blue-light, no-buzzer design and five-second crossing period remains a step to finish. I have not documented a verified final simulation or physical prototype. The sequence above describes my design goal. My next check is to record each light's timing and response to a button press.

## Reflection and next steps

I came into this project thinking mostly about what I wanted the system to do. Working through the wiring and code made me pay more attention to how I would test it. That experience connects to my interests in embedded systems, industrial automation, and Robotics & Autonomous Systems.

I'd like to add a dedicated walk indicator, improve button responsiveness, and try more realistic signal timing. Later, I want to use these skills in projects with additional sensors, motors, or a more capable microcontroller.
