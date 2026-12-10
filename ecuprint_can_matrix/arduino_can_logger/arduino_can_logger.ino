/*
 * Arduino MCP2515 CAN Bus Logger for OBD-II Port
 * -------------------------------------------------------------
 * Required Library: "mcp_can" by Cory J. Fowler (Install via Arduino Library Manager)
 * 
 * Hardware Wiring (Arduino Uno / Nano to MCP2515):
 *   VCC  -> 5V
 *   GND  -> GND
 *   CS   -> Pin 10 (or Pin 9 depending on jumper)
 *   SO   -> Pin 12 (MISO)
 *   SI   -> Pin 11 (MOSI)
 *   SCK  -> Pin 13 (SCK)
 *   INT  -> Pin 2  (Optional interrupt, polling used if disconnected)
 * 
 * MCP2515 to Car OBD-II Connector:
 *   CAN_H -> OBD-II Pin 6  (CAN High)
 *   CAN_L -> OBD-II Pin 14 (CAN Low)
 *   GND   -> OBD-II Pin 4 or Pin 5 (Chassis / Signal GND)
 * 
 * IMPORTANT NOTE ON CRYSTAL FREQUENCY:
 *   Most standalone blue MCP2515 boards use an 8 MHz crystal (marked "8.000").
 *   Shields often use a 16 MHz crystal (marked "16.000").
 *   Check your board crystal and set CAN_CRYSTAL below accordingly!
 */

#include <SPI.h>
#include <mcp_can.h>

// ================= USER CONFIGURATION =================
const int SPI_CS_PIN = 10;          // Chip Select Pin (usually 10 on Uno/Nano)
const int CAN_INT_PIN = 2;          // Interrupt Pin (Pin 2 supports external interrupt)

// Most modern vehicle OBD-II buses operate at 500 kbps (CAN_500KBPS)
// Set CAN_8MHZ or CAN_16MHZ matching the metal oscillator crystal on your MCP2515 module
#define CAN_SPEED       CAN_500KBPS
#define CAN_CRYSTAL     MCP_8MHZ      // Change to MCP_16MHZ if your crystal says 16.000

// Set to MCP_LISTENONLY if you only want to passively sniff without acknowledging frames,
// or MCP_NORMAL for standard operation
#define CAN_OPERATING_MODE MCP_LISTENONLY
// ======================================================

MCP_CAN CAN0(SPI_CS_PIN);

unsigned long rxId;
byte len = 0;
byte rxBuf[8];
char msgString[128];
unsigned long lastTimestamp = 0;

void setup() {
  Serial.begin(115200);
  while (!Serial) {
    ; // Wait for serial port to connect
  }

  Serial.println(F("=================================================="));
  Serial.println(F("     ARDUINO MCP2515 CAR OBD-II CAN LOGGER        "));
  Serial.println(F("=================================================="));

  // Initialize MCP2515
  if (CAN0.begin(CAN_OPERATING_MODE, CAN_SPEED, CAN_CRYSTAL) == CAN_OK) {
    Serial.println(F("[OK] MCP2515 Initialized Successfully!"));
  } else {
    Serial.println(F("[ERROR] Failed to initialize MCP2515. Check wiring & crystal!"));
    while (1) {
      delay(1000);
    }
  }

  pinMode(CAN_INT_PIN, INPUT);
  
  Serial.println(F("Listening for CAN frames on OBD-II bus..."));
  Serial.println(F("Format: TIMESTAMP_MS, CAN_ID_HEX, IS_EXT, DLC, DATA_BYTES, DELTA_MS"));
  Serial.println(F("--------------------------------------------------"));
}

void loop() {
  // Check if data is available (using INT pin or SPI read status)
  if (!digitalRead(CAN_INT_PIN) || CAN0.checkReceive() == CAN_MSGAVAIL) {
    unsigned long currentMillis = millis();
    unsigned long delta = currentMillis - lastTimestamp;
    lastTimestamp = currentMillis;

    // Read message: rxId, len, rxBuf
    CAN0.readMsgBuf(&rxId, &len, rxBuf);

    bool isExtended = (rxId & 0x80000000) == 0x80000000;
    unsigned long cleanId = isExtended ? (rxId & 0x1FFFFFFF) : (rxId & 0x000007FF);

    // Print CSV-like structured format for easy parsing
    // Format: TIME_MS, 0xHEX_ID, EXT(0/1), DLC, D0 D1 D2 D3 D4 D5 D6 D7, DELTA_MS
    Serial.print(currentMillis);
    Serial.print(F(",0x"));
    if (cleanId < 0x10) Serial.print(F("00"));
    else if (cleanId < 0x100) Serial.print(F("0"));
    Serial.print(cleanId, HEX);
    
    Serial.print(F(","));
    Serial.print(isExtended ? 1 : 0);
    Serial.print(F(","));
    Serial.print(len);
    Serial.print(F(","));

    for (byte i = 0; i < len; i++) {
      if (rxBuf[i] < 0x10) Serial.print(F("0"));
      Serial.print(rxBuf[i], HEX);
      if (i < len - 1) Serial.print(F(" "));
    }

    Serial.print(F(","));
    Serial.println(delta);
  }
}
