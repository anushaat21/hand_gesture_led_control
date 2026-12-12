// Reads a 5-character message such as "01100" from USB serial
// and switches LEDs on pins D2 to D6 (thumb to pinky).
const int pins[5] = {2, 3, 4, 5, 6};

void setup() {
  Serial.begin(9600);
  Serial.setTimeout(20);
  for (int i = 0; i < 5; i++) pinMode(pins[i], OUTPUT);
}

void loop() {
  if (Serial.available()) {
    String s = Serial.readStringUntil('\n');
    if (s.length() >= 5) {
      for (int i = 0; i < 5; i++)
        digitalWrite(pins[i], s[i] == '1' ? HIGH : LOW);
    }
  }
}
