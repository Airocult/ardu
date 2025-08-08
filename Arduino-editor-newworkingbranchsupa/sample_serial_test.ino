/*
 * Serial Monitor Test
 * This sketch tests the serial monitor functionality
 */

void setup() {
  // Initialize serial communication at 9600 baud rate
  Serial.begin(9600);
  // Wait for serial port to connect
  while (!Serial) {
    ; // wait for serial port to connect. Needed for native USB port only
  }
  Serial.println("Serial Monitor Test - Setup Complete");
  
  // Initialize built-in LED
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
  // Blink the LED
  digitalWrite(LED_BUILTIN, HIGH);
  Serial.println("LED ON");
  delay(1000);
  
  digitalWrite(LED_BUILTIN, LOW);
  Serial.println("LED OFF");
  delay(1000);
  
  // Print some values that can be used for plotting
  // Random value between 0 and 100
  int randomValue = random(0, 100);
  Serial.println(randomValue);
  
  // Print current time in milliseconds
  Serial.print("Time (ms): ");
  Serial.println(millis());
}