#include <Arduino_RouterBridge.h>
#include "icons.h"
#include <Arduino_LED_Matrix.h>

Arduino_LED_Matrix matrix;

void detected_label(String label)  {
  if (label == "five")  {
    matrix.loadFrame(Five);
  } else if (label == "good")  {
      matrix.loadFrame(ThumbsUp);
  } else if (label == "peace")  {
      matrix.loadFrame(Peace);
  } else if (label == "neut")  {
      matrix.loadFrame(Fist);
  }
}

void setup() {
  // put your setup code here, to run once:
  matrix.begin();
  matrix.clear();
  Serial.begin(115200);
  Bridge.begin();
  Bridge.provide_safe("detected_label", detected_label);
}

void loop() {
  // put your main code here, to run repeatedly:

}
