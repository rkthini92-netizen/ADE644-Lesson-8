# MBA Business Reflection

**Student Name:** `Karrthini Raju`

> Answer each question in 150–250 words.

---

## 1. Provisioning Economics & Customer Onboarding

*How does SoftAP provisioning impact Customer Acquisition Cost (CAC), field installation labor, and support ticket volume compared to pre-flashed credentials or Bluetooth Low Energy (BLE) provisioning?*

Getting a device onto Wi-Fi sounds like a small step, but it costs real money when a company installs thousands of units. With pre-flashed credentials, the Wi-Fi password is built into the code. Every site needs its own firmware, and if the customer changes their router password, someone has to visit and fix it. Those trips add up quickly.
BLE setup is easier for users, but the company then needs a mobile app for both Android and iPhone. That app has to be updated and supported every year, which is another ongoing cost.
SoftAP avoids both problems. The device creates its own network, the user connects with any phone, opens 192.168.4.1 and types in the Wi-Fi details. No app and no technician are needed. Setup takes a few minutes, so labour cost per unit goes down and there are fewer "can't connect" support calls.
Easy setup also helps lower Customer Acquisition Cost. Fewer customers give up or return the product. The only downside is that the setup page sometimes doesn't open by itself, but the savings are much bigger than this small problem.



---

## 2. Security & Credential Lifecycle Management

*Why is separating Wi-Fi credentials (via NVS/SoftAP) from cloud API keys (`APP_KEY` / `APP_SECRET`) critical, and what risks arise if device-level secrets are compromised in a B2B deployment of 10,000 units?*

The Wi-Fi password and the cloud API keys belong to different people. The Wi-Fi password belongs to the customer and can change any time, for example when they get a new router. With SoftAP, it is saved in the device memory, not in the code, so it can be reset by holding a button. The `APP_KEY` and `APP_SECRET` belong to the company and tell the cloud the device is real. If both were mixed into the code, every password change would need new firmware, and anyone who saw the code would see everything.
The risk becomes serious with 10,000 devices sharing one key. If a single device is stolen and opened, or the key is uploaded to GitHub by mistake, a hacker could control the whole fleet. They could switch devices off or send fake data. The company could face SLA penalties, lost contracts, fines under data protection laws, and the huge cost of updating every unit.
To prevent this, each device should have its own key, the chip memory should be encrypted, keys should be changed regularly through updates, and code should always be checked before it is pushed online.


---

## 3. Bidirectional State & SLA Accountability

*Why is Edge-to-Cloud state reporting (`sendPowerStateEvent` when `BtnA` is pressed) essential for enterprise Service Level Agreements (SLAs), energy auditing, and remote troubleshooting?*

When BtnA is pressed, the screen turns off and `sendPowerStateEvent` tells Sinric Pro about it. Without this, the dashboard would still say "ON" even though the screen is off. The company would be looking at wrong information.
This matters a lot for SLAs. A company might promise a client that screens will run 99% of business hours. If the client says a screen was off all afternoon, the event log shows what really happened. Maybe the device broke, which is the company's fault. Or maybe a staff member pressed the button, which is not. Without this record, the company could end up paying a penalty it doesn't owe.
The same records help with energy auditing. Since every ON and OFF is saved with a time, it is easy to work out how long each device ran and how much electricity it used. Many clients now need this for ESG reports.
It also makes troubleshooting cheaper. Support staff can check the dashboard before sending anyone out. If someone simply switched the device off, a phone call is enough. Problems get solved faster, and a small team can look after many devices.


---

## 4. Commercial Use-Case Adaptation

*Propose one concrete B2B or B2C commercial product built on this exact architecture (ESP32-S3 + SoftAP + Custom Cloud Elements). Define the target buyer, value proposition, and pricing model (hardware margin vs. recurring SaaS subscription).*

A good product for this setup is **VendLink+**, a smart add-on module for vending machines that sell fresh food and drinks.
The buyer is a Malaysian vending operator with around 50 to 500 machines in offices, universities, hospitals and factories. These operators have two big problems. Fresh items like sandwiches often expire before they are sold and end up in the bin. Staff also drive to check every machine, even when nothing is wrong.
The ESP32-S3 module goes inside the machine and connects to the site Wi-Fi using SoftAP. In Sinric Pro, the operator uses a toggle to turn on "Expiry Sale" and a slider to set a discount. The price on the machine changes right away, so items are sold instead of wasted. The module also checks the fridge temperature and jammed rows, and sends an alert to the operator's phone when something goes wrong. Technicians only visit the machine that needs repair.
For pricing, each module is sold at about RM349 when it costs RM120–150 to make. The main income comes from a monthly subscription of RM25–35 per machine. An operator with 200 machines brings in RM60,000–84,000 a year, and this income continues every year.
