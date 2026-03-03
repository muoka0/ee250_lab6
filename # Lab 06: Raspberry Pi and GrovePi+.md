# Lab 06: Raspberry Pi and GrovePi+
## 4. Reflection Questions

### 4.1. Git Command Sequence
To add a second file named `my_second_file.py` to a cloned repository and push it to GitHub, follow this path:

```bash
git clone git@github.com:my-name/my-imaginary-repo.git
cd my-imaginary-repo
touch my_second_file.py
# (now, use an editor like nano to add the print code)
git add my_second_file.py
git commit -m "Added the second python file for Lab 06"
git push origin main
```

### 4.2. Development Workflow
During this lab, I primarily modified files directly on the Raspberry Pi using the `nano` command-line text editor. This allowed for immediate testing of the hardware sensors without the need to constantly push and pull code between a VM and the Pi. To maintain a backup, I used `git push` from the Raspberry Pi to GitHub once my code was verified. In future labs, using the VS Code "Remote-SSH" extension might be more efficient, as it provides a full GUI editing experience while running and debugging code natively on the Pi.

### 4.3. Ultrasonic Polling and Protocol
Even if the `time.sleep()` function is removed from the while loop, a constant delay persists when calling `ultrasonicRead()`. By examining the `grovepi.py` library, it is clear that there is a built-in delay (typically around 60ms). This delay is necessary to allow the ultrasonic pulse to travel out, reflect off an object, and return to the sensor; polling faster than this would cause "echo" interference and result in inaccurate readings. 
Communication Protocol: The Raspberry Pi communicates with the Atmega328P microcontroller on the GrovePi board using the I2C (Inter-Integrated Circuit) protocol.



### 4.4. Analog-to-Digital Conversion (ADC)
The Rotary Angle Sensor outputs a variable analog voltage ranging from 0V to 5V. 
Conversion: The GrovePi’s Atmega328P chip features a 10-bit Analog-to-Digital Converter (ADC). This hardware maps the 0-5V analog range into 2^10 discrete digital steps, which results in the integer values between 0 and 1023 reported by the Python script.
RPi Limitation: The Raspberry Pi cannot perform this conversion directly because its GPIO pins are strictly digital. They are only designed to detect high (3.3V) or low (0V) states and lack an internal ADC to measure specific intermediate voltage levels.



### 4.5. LCD Debugging
If the LCD RGB Backlight is powered on but text is not appearing, I would use the following steps to debug:
1. Check I2C Bus: Run the terminal command `i2cdetect -y 1`. This scans the I2C bus to see which devices are active. I should see the LCD at address `0x3e` and the backlight at `0x62`. If these are missing, there is likely a loose physical connection.
2. Verify Drivers: Run `lsmod | grep i2c` to confirm that the I2C kernel drivers are loaded. If there is no output, I2C must be enabled via `sudo raspi-config`.
3. Adjust Physical Contrast: If the addresses are detected, I would adjust the physical potentiometer (the small blue screw) on the back of the LCD module. Sometimes the text is present but the contrast is set too low to be visible.