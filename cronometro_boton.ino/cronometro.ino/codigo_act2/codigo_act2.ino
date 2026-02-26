const int buttonPin = 2;  // Pin del botón
const int ledPin = 13;    // Pin del LED

void setup() {
  pinMode(buttonPin, INPUT);  // Configura el botón como entrada
  pinMode(ledPin, OUTPUT);    // Configura el LED como salida
}

void loop() {
  if (digitalRead(buttonPin) == HIGH) {  // Si el botón está presionado
    digitalWrite(ledPin, HIGH);           // Enciende el LED
  } else {
    digitalWrite(ledPin, LOW);            // Apaga el LED
  }
}
