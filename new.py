#include <Wire.h>
#include <LiquidCrystal_PCF8574.h>
#include <Servo.h>


LiquidCrystal_PCF8574 lcd(0x27); 


const int inSensorPin = 2;  
const int outSensorPin = 3; 
const int servoInPin = 9;   
const int servoOutPin = 10; 

Servo gateInServo;   
Servo gateOutServo;  

int parkingSpots = 4;  
int inSensorState = LOW;
int outSensorState = LOW;
int lastInSensorState = LOW;
int lastOutSensorState = LOW;

void setup() {
  pinMode(inSensorPin, INPUT);
  pinMode(outSensorPin, INPUT);
  gateInServo.attach(servoInPin);
  gateOutServo.attach(servoOutPin);

  lcd.begin(16, 2);  
  lcd.setBacklight(255);  
  lcd.setCursor(0, 0);
  lcd.print("Parking Spots: ");
  lcd.setCursor(0, 1);
  lcd.print(parkingSpots);

  Serial.begin(10000);
}

void loop() {
  inSensorState = digitalRead(inSensorPin);
  outSensorState = digitalRead(outSensorPin);

  
  if (inSensorState == HIGH && lastInSensorState == LOW) {
    
    if (parkingSpots > 0) {
      gateInServo.write(90); 
      Serial.println("Entry Gate Open");
      delay(3000); 
      gateInServo.write(0); 
      Serial.println("Entry Gate Closed");

      parkingSpots--;
      lcd.setCursor(0, 1);
      lcd.print("                "); 
      lcd.setCursor(0, 1);
      lcd.print(parkingSpots);
    } else {
      lcd.setCursor(0, 1);
      lcd.print("No Space Avail. ");
      Serial.println("No Parking Spots Available");
    }
  }

  
  if (outSensorState == HIGH && lastOutSensorState == LOW) {
    
    gateOutServo.write(90); 
    Serial.println("Exit Gate Open");
    delay(3000); 
    gateOutServo.write(0); 
    Serial.println("Exit Gate Closed");

    parkingSpots++;
    lcd.setCursor(0, 1);
    lcd.print("                "); 
    lcd.setCursor(0, 1);
    lcd.print(parkingSpots);
  }

  
  lastInSensorState = inSensorState;
  lastOutSensorState = outSensorState;

  
  Serial.print("In Sensor: ");
  Serial.print(inSensorState);
  Serial.print("  Out Sensor: ");
  Serial.print(outSensorState);
  Serial.print("  Parking Spots: ");
  Serial.println(parkingSpots);

  delay(100); 
  
}