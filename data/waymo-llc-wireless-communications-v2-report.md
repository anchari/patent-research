# Waymo LLC — Wireless Communications Patent Portfolio

> Analysis based on 29 issued U.S. patents and 5 published, pending U.S. applications, filed 2015–2025, as visible in USPTO records on December 2, 2026. Not included: unpublished applications, provisionals, and foreign filings. Compared against Tesla, Inc. (5 issued patents, 0 pending applications in the same scope). Scope: vehicular wireless communication; radar and lidar sensing antennas, wireless power, and wired in-vehicle networks are excluded.

About half of Waymo's in-scope filings (15 of 34) cover data links between a rotating sensor, such as a spinning lidar or radar, and the vehicle body. The rest fall into five smaller groups:

- **Lidar-based communication:** using lidar light to carry data between vehicles and roadside infrastructure (4 filings).
- **Pedestrian detection by radio:** using short-range radio to detect pedestrians' phones (3 filings).
- **Vehicle connectivity hardware:** a roof-mounted telematics unit with cellular, Wi-Fi and Bluetooth radios, plus an earlier roof antenna (5 filings).
- **Charging and depot links:** a radio link at the charging port, and asset tracking in depots (3 filings).
- **Other:** a millimeter-wave antenna (3 filings) and radio-interference mapping (1 filing).

## Where Waymo is innovating

### Data links between rotating sensors and the vehicle body

Waymo's roof-mounted lidar and some of its radars rotate continuously, so all the data they capture has to cross a rotating joint to reach the vehicle's computers. The conventional part for this, a slip ring, wears out and limits bandwidth. Waymo has five families of contactless alternatives:

- **Switched radio probes (2016–2018):** a probe on the rotating platform and a ring of probes on the base, with the receiving probe chosen by rotation angle (US9628170, US10033456, US10862579; Rosenband, Droz, Wang, Bruhis, Brown and Lenius).
- **Optical ring beam (2016–2019):** light sources on the rotating platform project a continuous ring of light onto the base, so a fixed photodetector stays inside the beam at every angle (US10291319, US10511384, US10870391; Karplus and Rogers).
- **Millimeter-wave waveguide through the bearing (2017–2023):** a waveguide through the center of the rotary bearing carries two channels in separate waveguide modes (US10522887, US11152675, US11688917, US12416719; Li, Izadian, Droz, Wang, Lenius, Karplus and Purvis). The two most recent patents claim the same design for a rotating radar (US11688917) and a rotating lidar (US12416719).
- **Dielectric waveguide cable (2019–2021):** a flexible plastic waveguide, instead of coaxial cable, carries millimeter-wave signals to the rotary joint along its axis (US10742315, US10965367, US11804896; Li, Wang and Sleator).
- **OFDM over an inductive gap (2020–2024):** the sensor's data is sent as an error-corrected, multi-carrier radio signal across inductively coupled loops on circuit boards, next to a separate wireless power link (US12216231, US20250130317A1; Qin and Karplus).

Over time the designs move from switching between simple radio probes (2016), to two-channel millimeter-wave links (2017), to the kind of modulation used in cellular networks applied to a gap of a few millimeters (2020).

### Lidar as a data link between vehicles and infrastructure

This family uses the lidar itself as a communication channel, with no separate radio (US11153010, US11616573, US12283988 and pending US20250219730A1; Pandit, Shand and Morse). One lidar modulates data onto its laser light, and a receiving lidar or roadside detector decodes it. The patents cover three uses:

- **Vehicle to vehicle:** one vehicle shares objects it has detected with another, which adds them to its 3D view of the surroundings (US11153010).
- **Vehicle to infrastructure:** a vehicle's lidar sends data to a roadside detector, which acts on it, for example to handle a ride hail (US11616573).
- **Infrastructure to vehicle:** a roadside transmitter sends data to a vehicle's lidar (US12283988).

Waymo filed a further application in this family in 2025.

### Detecting pedestrians from their phones' radio signals

This family uses short-range radio as a sensor rather than as a data link (US10377374, US10967856, US12122364; Droz). The vehicle broadcasts Bluetooth or Wi-Fi device-discovery signals, and responses from nearby phones indicate a likely pedestrian:

- **US10377374:** uses the radio responses as a check when the cameras can't confidently identify an object.
- **US10967856:** drops the camera condition and claims controlling the vehicle based on the radio detection alone.
- **US12122364:** adds a request for the phone's motion data, to tell a person walking from a phone sitting in a parked car.

### Vehicle connectivity hardware

Four patents cover a modular telematics unit, a roof-mounted housing holding the vehicle's radios and antennas (Statezni, Patil and Wang). Multi-carrier cellular, passenger Wi-Fi and Bluetooth phone detection are all common in vehicles; each patent claims a specific way of building or using them:

- **US11395370:** puts two cellular radios on different networks, a passenger Wi-Fi radio and other radios, with all their antennas, on a single circuit board in one vehicle-mountable housing.
- **US11849508:** places the two cellular transmit antennas at right angles to each other inside the unit, to reduce interference between them.
- **US11349187:** uses heat sinks inside the housing to block each Bluetooth antenna on one side, turning omnidirectional antennas into directional ones.
- **US11848487:** estimates where a phone is relative to the vehicle by comparing its signal strength at two Bluetooth radios.

The only earlier connectivity filing is a 2015 design for mounting LTE antennas on a carbon-fiber roof, which blocks radio signals (US9666937).

### Charging and depot links

Three filings address operating vehicles at charging sites and depots:

- **Charger data link:** an antenna at the vehicle's charging port forms a short-range, point-to-point radio link with a receiver on the charging plug, so data can be transferred while the vehicle charges (US12403790 and pending US20260070457A1; Statezni and Patil).
- **Depot asset tracking:** fixed radio beacons let a reader work out its own position from their signal strengths, and then locate tagged assets nearby (US12657412; Andre and Nachbar).

### Other: interference mapping and a millimeter-wave antenna

- **Interference mapping:** vehicles and fixed sites report the radio interference they measure, with locations. A central system maps it and sends the map to vehicles heading into affected areas (pending US20250166506A1; Fina, Perich and Ho).
- **Millimeter-wave antenna:** a single circuit-board antenna element with four feeds that supports two circular polarizations, described for millimeter-wave communications or radar (US11967764, US12355157 and pending US20250309561A1; Lim and Weinstein).

## Where Waymo is not innovating

The public record shows no issued patents or published applications in the areas below. Unpublished filings may still exist, and a missing area can mean the work is kept as a trade secret, bought from suppliers, or defined by industry standards, not that Waymo doesn't work on it.

- **Standards-based V2X (DSRC or C-V2X):** no filings on vehicle-to-vehicle or vehicle-to-infrastructure radio protocols. The only vehicle-to-vehicle and vehicle-to-infrastructure communication in the portfolio is the lidar-based family above.
- **Cellular modems and network protocols:** the telematics patents cover how radios and antennas are packaged and laid out, not modem design, handover, quality of service or 5G network features. Modems typically come from module suppliers, and network behavior is set by carriers and standards bodies.
- **Over-the-air software and map delivery:** no filings on how software, maps or models reach the fleet. This could be treated as internal software infrastructure or kept as a trade secret.
- **Remote assistance links:** Waymo has remote-assistance patents, but none that this search found covers the wireless link itself, such as its latency or reliability. They concern the operator's interface instead, which is outside this report's scope.
- **Satellite connectivity:** no filings.

## Competitive comparison: Tesla

| Category | Waymo (issued / pending) | Tesla (issued / pending) |
|---|---|---|
| Rotary Sensor Data Links | 14 / 1 (first 2016) | — |
| Lidar-Based V2V & V2I Communication | 3 / 1 (first 2019) | — |
| Optical Wireless Communication | 6 / 1 (first 2016) | — |
| Pedestrian Detection by Radio | 3 / 0 (first 2016) | — |
| Cellular & Bluetooth Connectivity | 5 / 0 (first 2015) | 1 / 0 (first 2007) |
| Vehicle Antenna Design | 3 / 1 (first 2015) | 1 / 0 (first 2023) |
| Depot & Charging Infrastructure Links | 2 / 1 (first 2021) | 2 / 0 (first 2012) |
| Spectrum & Interference Management | 0 / 1 (first 2023) | — |
| Vehicle Data Offload Management | — | 1 / 0 (first 2022) |
| **Filings (each counted once)** | **29 / 5** (first 2015) | **5 / 0** (first 2007) |

Cells count a filing once per category it's assigned to, so category rows sum to more than the totals.


**Scale.** In vehicular wireless communication, Waymo has about seven times as many visible filings as Tesla (34 against 5). Tesla files relatively few patents overall, so the gap may say more about filing practice than about engineering work. Filing trends are in Appendix B.

**Overlap.** The two companies overlap in three categories, with different inventions:

- **Antennas:** Tesla's multi-band antenna embedded under exterior glass, with a built-in heater to melt snow (US12444833, 2023), against Waymo's roof antenna mounting (US9666937, 2015) and millimeter-wave antenna family.
- **Charging links:** Tesla's charging connector sends a short-range wireless signal that unlatches the charge-port door (US8539990, US8627860, 2012). Waymo's charger patent is a data link (2021).
- **Connectivity:** Tesla's 2007 interface connects an electric vehicle to a network to monitor and control its battery (US7698078; Kelty, Tarpenning and Kohn). Waymo's 2020 telematics unit packages multiple cellular, Wi-Fi and Bluetooth radios.

**Unique areas.** Only Waymo has filings on rotating-sensor data links, lidar-based communication, pedestrian detection by radio and interference mapping. Only Tesla has a filing on managing how logs and sensor data are collected from vehicles over multiple network connections (US12756709, 2022).

## Key inventors and their areas of specialization

LinkedIn lookups weren't completed in this run: the web search tool would not reliably search by name. The three profile links below come from the previous Waymo report; other inventors weren't looked up, which doesn't mean they have no profile.

### Pierre-Yves Droz — Rotary links and pedestrian radio detection ([LinkedIn](https://www.linkedin.com/in/pierre-yves-droz-5b06062/))
10 issued patents, 0 pending applications, across Rotary Sensor Data Links and Pedestrian Detection by Radio. He is the sole inventor of the pedestrian-radio family (2016–2021), and co-inventor on the multi-probe and bearing-waveguide rotary families. He appears on both the earliest families and continuations filed through 2021–2023. Public sources identify a Pierre-Yves Droz as a co-founder of 510 Systems, acquired by Google in 2011, which places him among the earliest members of the self-driving hardware team.

### Min Wang — Millimeter-wave rotary links
10 issued patents, 0 pending, all in Rotary Sensor Data Links across three families (multi-probe, bearing waveguide, dielectric waveguide cable), filed 2016–2023.

### Paul Karplus — Optical and inductive rotary links
7 issued patents and 1 pending application across Rotary Sensor Data Links and Optical Wireless Communication: the optical ring-beam family, the bearing-waveguide continuations and the OFDM inductive link (2016–2024). A public org-chart profile describes him as a Waymo hardware engineer working on self-driving electronics since 2013, previously at Mission Motors and Tesla.

### Zhe Li — Waveguide rotary joints
7 issued patents, 0 pending, in Rotary Sensor Data Links: the bearing-waveguide and dielectric-waveguide-cable families (2017–2023). First-named inventor on both families.

### Samuel Lenius — Rotary link mechanics
6 issued patents, 0 pending (listed as both Samuel Lenius and Samuel William Lenius), in Rotary Sensor Data Links across the multi-probe and bearing-waveguide families (2016–2023).

### Dieter Statezni and Sangram Patil — Telematics and depot connectivity (Patil: [LinkedIn](https://www.linkedin.com/in/sangram-patil-277a5522/))
Each has 5 issued patents and 1 pending application, across Cellular & Bluetooth Connectivity and Depot & Charging Infrastructure Links: the modular telematics unit (cellular and Bluetooth) and the antenna-on-charger family (2020–2025). They are named on Waymo's most recent in-scope application (2025). Sangram Patil has held hardware roles at Waymo, Apple and Tesla.

### Jamal Izadian — Bearing-waveguide rotary joint
4 issued patents, 0 pending, all in the bearing-waveguide family (2017–2023).

### Sharon Wang — Telematics unit
4 issued patents, 0 pending, in Cellular & Bluetooth Connectivity: both telematics families (2020–2022).

### Salil Shree Pandit, Mark Alexander Shand and Reed Gerard Alexander Morse — Lidar-based communication
Each has 3 issued patents and 1 pending application, all in the lidar-communication family (2019–2025), in Lidar-Based V2V & V2I Communication. A University of Arizona feature (2022) describes Mark Shand as a Waymo lidar software engineer and Wyant College of Optical Sciences alumnus.

### Daniel L. Rosenband, Etai Bruhis and Adam Brown — Multi-probe rotary link (Rosenband: [LinkedIn](https://www.linkedin.com/in/daniel-rosenband-4296266/))
Each has 3 issued patents, 0 pending, all in the multi-probe rotary-link family (2016–2018). Rosenband, the lead inventor, joined Waymo in 2013 and leads compute systems and silicon; he previously founded Sandburst, a networking-silicon startup acquired by Broadcom.

### Jeffrey Rogers — Optical rotary link
3 issued patents, 0 pending, all in the optical ring-beam family (2016–2019), with Paul Karplus.

### Michael Sleator — Dielectric waveguide cable
3 issued patents, 0 pending, all in the dielectric-waveguide-cable family (2019–2021).

### Kyla Purvis — Bearing-waveguide continuations
3 issued patents, 0 pending, on the later bearing-waveguide continuations (2019–2023).

### Edwin Lim and Marvin Weinstein — Millimeter-wave antenna
Each has 2 issued patents and 1 pending application, all in the dual-circular-polarization antenna family (2021–2025).

### Youming Qin — OFDM rotary link
1 issued patent and 1 pending application, in the OFDM rotary-link family (2020–2024), with Paul Karplus.

## Summary

About half of Waymo's public wireless-communications filings cover data links between its rotating sensors and the vehicle body. The rest cover lidar-based vehicle-to-vehicle and vehicle-to-infrastructure communication, radio detection of pedestrians' phones, telematics hardware, and links at chargers and depots. The public record shows no filings on cellular modems or network protocols, standards-based V2X, or over-the-air software delivery. That may reflect purchased components, industry standards or trade secrets rather than a lack of work. Tesla's in-scope portfolio is much smaller and covers different inventions: a glass-embedded antenna, a wirelessly triggered charge-port door, an early battery-monitoring connection, and management of data collection from its vehicles.

## Appendix A: Patent reference

### Rotary Sensor Data Links

**[US9628170](https://patents.google.com/patent/US9628170/en) — Devices and Methods for a Rotary Joint with Multiple Wireless Links**  
Issued 2017 · Daniel L. Rosenband, Pierre-Yves Droz, Min Wang, Etai Bruhis, Adam Brown, Samuel William Lenius  
Claims: 20 total, 3 independent · Breadth: Broad  

A spinning sensor head needs a data link to the fixed base of the vehicle that does not rely on slip rings, which wear out. This patent places one wireless probe on the rotating platform and a ring of probes on the stationary one, and switches to whichever stationary probe is best aligned as the head turns. Picking the receiver by rotation angle keeps a short, strong link at every orientation.

**[US10291319](https://patents.google.com/patent/US10291319/en) — Devices and Methods for Optical Communication in a Rotary Platform**  
Issued 2019 · Paul Karplus, Jeffrey Rogers · Also: Optical Wireless Communication  
Claims: 19 total, 3 independent · Breadth: Narrow  

Moving data off a rotating lidar head with light instead of radio. Light sources around the rotating platform form a ring-shaped beam on the stationary platform, so a fixed photodetector always sits inside the beam as the head spins. This gives a contactless optical data link immune to the alignment problems of a single beam.

**[US10033456](https://patents.google.com/patent/US10033456/en) — Devices and Methods for a Rotary Joint with Multiple Wireless Links**  
Issued 2018 · Daniel L. Rosenband, Pierre-Yves Droz, Min Wang, Etai Bruhis, Adam Brown, Samuel William Lenius  
Claims: 20 total, 3 independent · Breadth: Broad  

Continuation of the multi-probe rotary link family, covering the device itself. A signal conditioner selects, based on the rotating platform's current orientation, which of several stationary probes communicates wirelessly with the rotating probe. Its 73-word claim is the shortest in the portfolio.

**[US10522887](https://patents.google.com/patent/US10522887/en) — A Communication System for a Vehicle Comprising a Dual Channel Rotary Joint Coupled to a Plurality of Interface Waveguides for Coupling Electromagnetic Signals Between Plural Communication Chips**  
Issued (lapsed, maintenance fee unpaid) 2019 · Zhe Li, Jamal Izadian, Pierre-yves Droz, Min Wang  
Claims: 18 total, 3 independent · Breadth: Narrow  

A rotating sensor needs a high-bandwidth, two-channel link to the vehicle. Millimeter-wave chips on each side couple signals through waveguides and a septum into a rotary joint, carrying two channels in separate waveguide modes. The original, highly detailed claim (406 words) lapsed for non-payment of maintenance fees; later continuations broadened it.

**[US10862579](https://patents.google.com/patent/US10862579/en) — Devices and Methods for a Rotary Joint with Multiple Wireless Links**  
Issued 2020 · Daniel L. Rosenband, Pierre-Yves Droz, Min Wang, Etai Bruhis, Adam Brown, Samuel William Lenius  
Claims: 19 total, 3 independent · Breadth: Moderate  

A later continuation of the multi-probe rotary link family. It adds a sensor that reads a marked detection region on the opposite platform to determine the current rotation angle, which then drives the choice of receiving probe. The added sensing details make it narrower than its parents.

**[US10511384](https://patents.google.com/patent/US10511384/en) — Devices and Methods for Optical Communication in a Rotary Platform**  
Issued (lapsed, maintenance fee unpaid) 2019 · Paul Karplus, Jeffrey Rogers · Also: Optical Wireless Communication  
Claims: 18 total, 3 independent · Breadth: Moderate  

Continuation of the ring-beam optical rotary link, claimed as a method. Sensor data on the rotating platform modulates the light sources, and the stationary detector inside the ring-shaped beam recovers it. Lapsed for non-payment of maintenance fees.

**[US10742315](https://patents.google.com/patent/US10742315/en) — Automotive Communication System with Dielectric Waveguide Cable and Wireless Contactless Rotary Joint**  
Issued (lapsed, maintenance fee unpaid) 2020 · Zhe Li, Min Wang, Michael Sleator  
Claims: 20 total, 3 independent · Breadth: Moderate  

Connecting a rotary joint to a radio a short distance away without lossy coaxial cable. A flexible dielectric waveguide cable runs from an antenna to the rotary joint, aligned with the axis of rotation, so millimeter-wave signals pass across the joint in both directions. Lapsed for non-payment of maintenance fees.

**[US11152675](https://patents.google.com/patent/US11152675/en) — Communication System for LIDAR Sensors Used in a Vehicle Comprising a Rotary Joint With a Bearing Waveguide for Coupling Signals With Communication Chips**  
Issued 2021 · Zhe Li, Jamal Izadian, Pierre-yves Droz, Min Wang, Samuel Lenius, Paul Karplus, Kyla Purvis  
Claims: 20 total, 3 independent · Breadth: Moderate  

Continuation of the dual-channel waveguide rotary joint. Signals pass through a waveguide placed in the center of the rotary joint's bearing, linking antennas on the rotating and fixed communication units. Running the waveguide through the bearing keeps the link compact and on-axis.

**[US10870391](https://patents.google.com/patent/US10870391/en) — Devices and Methods for Optical Communication in a Rotary Platform**  
Issued (lapsed, maintenance fee unpaid) 2020 · Paul Karplus, Jeffrey Rogers · Also: Optical Wireless Communication  
Claims: 19 total, 3 independent · Breadth: Moderate  

Continuation of the ring-beam optical rotary link covering the reverse direction. Instructions modulated onto the light ring travel from one platform to control a device on the other, giving a contactless command channel across the rotary joint. Lapsed for non-payment of maintenance fees.

**[US10965367](https://patents.google.com/patent/US10965367/en) — Automotive Communication System with Dielectric Waveguide Cable and Wireless Contactless Rotary Joint**  
Issued (lapsed, maintenance fee unpaid) 2021 · Zhe Li, Min Wang, Michael Sleator  
Claims: 20 total, 3 independent · Breadth: Moderate  

Continuation of the dielectric waveguide cable rotary link, claimed as a system. Two communication units talk across a rotary joint through a dielectric waveguide cable whose end is aligned with the axis of rotation. Lapsed for non-payment of maintenance fees.

**[US12216231](https://patents.google.com/patent/US12216231/en) — Systems and Methods for Data Communication via a Rotary Link**  
Issued 2025 · Youming Qin, Paul Karplus  
Claims: 18 total, 3 independent · Breadth: Narrow  

Sending a lidar's high-rate data and power across the gap of a spinning sensor at once. Inductively coupled loops on circuit boards carry the data as an error-corrected, multi-carrier (OFDM) radio signal, alongside a separate wireless power transformer. It applies cellular-style modulation to a link only millimeters long.

**[US11804896](https://patents.google.com/patent/US11804896/en) — Automotive Communication System with Dielectric Waveguide Cable and Wireless Contactless Rotary Joint**  
Issued 2023 · Zhe Li, Min Wang, Michael Sleator  
Claims: 20 total, 3 independent · Breadth: Broad  

A further continuation of the dielectric waveguide cable rotary link. Its method claim needs only an antenna sending signals across a rotary joint into a dielectric waveguide cable whose end is aligned with the rotation axis. Broader than both earlier family members, and still in force.

**[US11688917](https://patents.google.com/patent/US11688917/en) — Radar System for Use in a Vehicle Comprising a Rotary Joint Where a Non-Rotational Unit is Fixed to the Vehicle and a Rotational Unit Includes Antennas Configured for Use With Radar Signals**  
Issued 2023 · Zhe Li, Jamal Izadian, Pierre-yves Droz, Min Wang, Samuel Lenius, Paul Karplus, Kyla Purvis  
Claims: 18 total, 3 independent · Breadth: Moderate  

Continuation of the bearing-waveguide rotary joint aimed at radar. The same through-bearing waveguide connects a fixed unit to a rotating unit whose antennas transmit the signals as radar. It extends the communication design to feeding a spinning radar.

**[US12416719](https://patents.google.com/patent/US12416719/en) — Waveguide Apparatus with High Speed Dual Channel Wireless Contactless Rotary Joint**  
Issued 2025 · Zhe Li, Jamal Izadian, Pierre-yves Droz, Min Wang, Samuel Lenius, Paul Karplus, Kyla Purvis  
Claims: 20 total, 3 independent · Breadth: Moderate  

Continuation of the bearing-waveguide rotary joint aimed at lidar. The waveguide through the bearing carries lidar data from a spinning lidar sensor to the fixed unit on the vehicle. Together with its radar sibling, it shows the family being split by sensor type.

**[US20250130317A1](https://patents.google.com/patent/US20250130317A1/en) — Systems and Methods for Data Communication via a Rotary Link**  
Published Application (Pending) 2025 · Youming Qin, Paul Karplus  

Pending continuation of the OFDM rotary data link. A rotating sensor portion encodes its data with error correction and transmits it as a multi-carrier radio signal across the gap to the stationary portion. Pending, so its final claims may still change.

### Lidar-Based V2V & V2I Communication

**[US11153010](https://patents.google.com/patent/US11153010/en) — LIDAR BASED COMMUNICATION**  
Issued 2021 · Salil Shree Pandit, Mark Alexander Shand, Reed Gerard Alexander Morse · Also: Optical Wireless Communication  
Claims: 18 total, 3 independent · Breadth: Narrow  

Vehicles and roadside units could share what they see without a radio link. One lidar modulates data onto its laser light, and a second vehicle's lidar receives and demodulates it, then updates its 3D map of the surroundings with the shared object data. It turns lidar sensors into an optical vehicle-to-vehicle data channel.

**[US11616573](https://patents.google.com/patent/US11616573/en) — LIDAR BASED COMMUNICATION**  
Issued 2023 · Salil Shree Pandit, Mark Alexander Shand, Reed Gerard Alexander Morse · Also: Optical Wireless Communication  
Claims: 20 total, 3 independent · Breadth: Broad  

Continuation of the lidar communication family, aimed at infrastructure. A vehicle's lidar emits a modulated optical signal that a roadside detector receives, and the system acts on the data, for example to handle vehicle hailing. Broader than its parent, with few required elements.

**[US12283988](https://patents.google.com/patent/US12283988/en) — LIDAR BASED COMMUNICATION**  
Issued 2025 · Salil Shree Pandit, Mark Alexander Shand, Reed Gerard Alexander Morse · Also: Optical Wireless Communication  
Claims: 20 total, 2 independent · Breadth: Broad  

A further continuation of the lidar communication family, in the infrastructure-to-vehicle direction. An infrastructure transmitter sends a modulated optical data signal to a vehicle's lidar. At 74 words, it is one of the broadest claims in the portfolio.

**[US20250219730A1](https://patents.google.com/patent/US20250219730A1/en) — LIDAR BASED COMMUNICATION**  
Published Application (Pending) 2025 · Salil Shree Pandit, Mark Alexander Shand, Reed Gerard Alexander Morse · Also: Optical Wireless Communication  

Pending continuation of the lidar communication family. It describes receiving data carried on modulated lidar light between vehicles and infrastructure, and updating the vehicle's view of its environment. A pending continuation keeps the family open for new claims.

### Pedestrian Detection by Radio

**[US10377374](https://patents.google.com/patent/US10377374/en) — Detection of Pedestrian Using Radio Devices**  
Issued 2019 · Pierre-yves Droz  
Claims: 14 total, 3 independent · Breadth: Moderate  

Cameras can miss or misidentify pedestrians. The vehicle broadcasts a short-range device-discovery signal on all channels, and when its optical data is uncertain, checks whether responses come from a pedestrian's phone. It turns everyday phone radios into a backup pedestrian detector.

**[US10967856](https://patents.google.com/patent/US10967856/en) — Detection of Pedestrian Using Radio Devices**  
Issued 2021 · Pierre-yves Droz  
Claims: 20 total, 3 independent · Breadth: Broad  

Continuation of the pedestrian radio detection family. It claims transmitting a discovery signal on at least two channels, deciding from the response that a pedestrian is nearby, and controlling the vehicle accordingly. Broader than the parent: it drops the camera-confidence condition.

**[US12122364](https://patents.google.com/patent/US12122364/en) — Detection of Pedestrian Using Radio Devices**  
Issued 2024 · Pierre-yves Droz  
Claims: 17 total, 3 independent · Breadth: Moderate  

A further continuation of the pedestrian radio detection family. After a nearby device answers the vehicle's discovery signal, the vehicle requests that device's motion data and uses it to confirm the device belongs to a pedestrian. Asking for motion data separates phones in parked cars from people walking.

### Cellular & Bluetooth Connectivity

**[US9666937](https://patents.google.com/patent/US9666937/en) — LTE MIMO Antenna System for Automotive Carbon Fiber Rooftops**  
Issued 2017 · Vijay Asrani, Felix Jose Alvarez Rivera, Douglas Blake Kough · Also: Vehicle Antenna Design  
Claims: 17 total, 3 independent · Breadth: Moderate  

Carbon-fiber roofs block radio signals, which complicates mounting cellular antennas. This design places two metal supports on a non-metallic roof as ground planes and mounts LTE MIMO antenna pairs on them. It is Waymo's earliest in-scope filing (2015) and its only one about passenger-car cellular antennas.

**[US11395370](https://patents.google.com/patent/US11395370/en) — Enhancing Vehicle Connectivity using a Modular Telematics Control Unit**  
Issued 2022 · Dieter Statezni, Sangram Patil, Sharon Wang  
Claims: 18 total, 3 independent · Breadth: Narrow  

A robotaxi needs reliable cellular data and in-cabin Wi-Fi. A modular telematics unit combines two cellular radios on different networks, a Wi-Fi radio for passengers and other radios, all on one board in a single roof-mountable housing. Two carriers give redundancy when one network drops out.

**[US11349187](https://patents.google.com/patent/US11349187/en) — Modular Telematics Control Unit with Directional Bluetooth Low Energy**  
Issued 2022 · Dieter Statezni, Sangram Patil, Sharon Wang  
Claims: 20 total, 3 independent · Breadth: Moderate  

A vehicle needs to know where a rider's phone is relative to the car. The telematics unit holds several Bluetooth Low Energy radios with omnidirectional antennas, and a heat sink beside each antenna blocks it in one direction, making each radio directional. This reuses an existing thermal part as an RF shield.

**[US11848487](https://patents.google.com/patent/US11848487/en) — Modular Telematics Control Unit with Directional Bluetooth Low Energy**  
Issued 2023 · Dieter Statezni, Sangram Patil, Sharon Wang  
Claims: 20 total, 3 independent · Breadth: Broad  

Continuation of the directional Bluetooth telematics unit, claimed as a method. The vehicle compares the signal strength of a phone's connections to two Bluetooth radios to estimate where the phone is. A short claim (88 words) covering a widely used positioning technique.

**[US11849508](https://patents.google.com/patent/US11849508/en) — Enhancing Vehicle Connectivity using a Modular Telematics Control Unit**  
Issued 2023 · Dieter Statezni, Sangram Patil, Sharon Wang  
Claims: 18 total, 3 independent · Breadth: Moderate  

Continuation of the modular telematics unit. It claims the two-carrier cellular design with the two transmit antennas placed at right angles to each other to increase isolation and spatial diversity. It drops the parent's Wi-Fi and other radios from the claim and adds the antenna layout instead.

### Vehicle Antenna Design

**[US11967764](https://patents.google.com/patent/US11967764/en) — Single Antenna with Dual Circular Polarizations and Quad Feeds for Millimeter Wave Applications**  
Issued 2024 · Edwin Lim, Marvin Weinstein  
Claims: 20 total, 3 independent · Breadth: Narrow  

Millimeter-wave systems need compact antennas that handle both circular polarizations. A layered circuit-board antenna with four feeds around an opening over a through-hole radiates both left- and right-hand circular polarization from a single element. Suitable for vehicle communications or radar at millimeter-wave frequencies.

**[US12355157](https://patents.google.com/patent/US12355157/en) — Single Antenna with Dual Circular Polarizations and Quad Feeds for Millimeter Wave Applications**  
Issued 2025 · Edwin Lim, Marvin Weinstein  
Claims: 20 total, 3 independent · Breadth: Moderate  

Continuation of the dual-circular-polarization antenna, covering how to make it. The method layers metal and dielectric sheets, forms the feeds in an opening aligned with a through-hole, and surrounds it with vias. Shorter and broader than the parent's structural claim.

**[US20250309561A1](https://patents.google.com/patent/US20250309561A1/en) — Single Antenna with Dual Circular Polarizations and Quad Feeds for Millimeter Wave Applications**  
Published Application (Pending) 2025 · Edwin Lim, Marvin Weinstein  

Pending continuation of the dual-circular-polarization antenna family. It describes the same single-element, four-feed antenna that supports two circular polarizations at millimeter-wave frequencies. Pending, so its final claims may still change.

### Depot & Charging Infrastructure Links

**[US12403790](https://patents.google.com/patent/US12403790/en) — Antenna on Charger Infrastructure**  
Issued 2025 · Dieter Statezni, Sangram Patil  
Claims: 14 total, 1 independent · Breadth: Narrow  

A robotaxi parked at a charger is an opportunity to move large amounts of data. A patch antenna at or near the charging port forms a short-range, point-to-point radio link to a receiver on the charging plug, within 1.5 meters. It ties bulk data transfer to the moment the vehicle is plugged in.

**[US12657412](https://patents.google.com/patent/US12657412/en) — WIRELESS ANCHORS FOR ASSET TRACKING**  
Issued 2026 · David Andre, Erich Karl Nachbar  
Claims: 20 total, 2 independent · Breadth: Narrow  

Fleet depots need to locate tagged equipment and parts. Fixed anchor beacons broadcast their identity, a reader estimates its own position from their signal strengths and environmental readings, and then locates nearby asset tags. It applies fleet-scale radio positioning to depot logistics.

**[US20260070457A1](https://patents.google.com/patent/US20260070457A1/en) — Antenna on Charger Infrastructure**  
Published Application (Pending) 2026 · Dieter Statezni, Sangram Patil  

Pending continuation of the antenna-on-charger family. A high-throughput transmitter next to the vehicle's charging port talks point to point with a receiver on the charging equipment. Filed in 2025, it shows Waymo still extending depot connectivity claims.

### Spectrum & Interference Management

**[US20250166506A1](https://patents.google.com/patent/US20250166506A1/en) — Universal Spectrum Utilization Exchange for Radio Frequency Interference Mitigation and Avoidance**  
Published Application (Pending) 2025 · Michael Dane Fina, Filip Perich, Kenneth T. Ho  

Radio interference degrades both radar and communications, and varies by place. Vehicles and fixed sites report the interference they measure, with locations; a central system builds a map of power and frequency and sends it to vehicles heading into those areas. It uses the fleet as a crowdsourced spectrum monitor.


## Appendix B: Portfolio details

Filing activity, origin, claim strength and coverage, for readers who want the mechanics behind the analysis above.

### Filing activity

| Year | Issued | Published (pending) | Total | New families |
|---|---|---|---|---|
| 2015 | 1 | 0 | 1 | 1 |
| 2016 | 3 | 0 | 3 | 3 |
| 2017 | 2 | 0 | 2 | 1 |
| 2018 | 1 | 0 | 1 | 0 |
| 2019 | 6 | 0 | 6 | 2 |
| 2020 | 4 | 0 | 4 | 3 |
| 2021 | 6 | 0 | 6 | 2 |
| 2022 | 3 | 0 | 3 | 1 |
| 2023 | 2 | 1 | 3 | 1 |
| 2024 | 1 | 1 | 2 | 0 |
| 2025 * | 0 | 3 | 3 | 0 |
| 2026 * | 0 | 0 | 0 | 0 |

\* Incomplete: most filings from roughly June 2025 onward are not yet published.


<!--CHART1-->

*Filings are counted in the year they were filed, by status. Continuations are counted in their own filing year, so active continuation work inflates later years; dots mark new invention families (the first filing in each family). Most filings from the last ~18 months (about June 2025 onward) are not yet published, so the apparent drop in 2025–2026 is an artifact of the public record, not a slowdown.*

Filing peaked in 2019 and 2021 at six filings each, driven largely by continuations of the 2016–2017 rotary-link and pedestrian families. New families arrived steadily at one to three a year from 2015 to 2023; none from 2024–2025 is visible yet, which the incomplete window could easily explain.

### Origin and filing pattern

The portfolio is home-grown. All 34 filings name Waymo LLC as assignee, with Waymo Holding Inc. appearing only as an intermediate owner, and the inventor teams are Waymo hardware engineers, several dating back to Google's self-driving project. One of the most prolific inventors, Pierre-Yves Droz, co-founded 510 Systems, which Google acquired in 2011. Waymo's assignment records also include three 2005–2008 RFID child-seat patents that predate the company; they look like acquired patents and are excluded as in-cabin sensing, not communication.

Waymo is a large filer (about 3,400 U.S. applications across all subjects), so these filings shouldn't be read as corporate strategy. Within the subject area, the record suggests a shift (an inference): from 2016 to 2021 the new families were mostly internal sensor links, while most new families since 2020 have addressed external connectivity or fleet operations (telematics, charger links, depot asset tracking, crowdsourced interference mapping). Waymo also let five rotary-link patents lapse for non-payment of maintenance fees, including the original filings in two families, while keeping their broader continuations alive. That may reflect pruning of superseded designs; the record doesn't show the reason.

### Portfolio strength (experimental)

*This section is experimental. It rates issued patents only, from a reading of their claims; the method is still being refined, and the results are not a legal opinion on validity or infringement.*

All 29 issued patents are rated. The 5 pending applications are excluded because their claims are likely to change during examination. Five of the 29 issued patents have lapsed for non-payment of maintenance fees (US10522887, US10511384, US10742315, US10870391, US10965367) and are no longer enforceable. They're kept in the counts below because they're still part of the published record.

| Measure (29 issued patents) | Value |
|---|---|
| Median total claims | 20 |
| Median independent claims | 3 |
| Median shortest independent claim | 144 words |
| Rated Broad / Moderate / Narrow | 7 / 14 / 8 |


**Broadest patents**

- **US10033456** (73 words): selecting, based on a rotating platform's orientation, which of several stationary probes communicates wirelessly with a probe on the rotating platform. Any multi-antenna contactless rotary link that switches receivers by angle would likely fall within it.
- **US12283988** (74 words): an infrastructure transmitter sending data to a vehicle's lidar on a modulated optical signal. It's hard to avoid for anyone who uses lidar as a data receiver.
- **US11848487** (88 words): a vehicle comparing a remote device's signal strength at two Bluetooth radios to work out where the device is. The technique is common, which makes the claim broad but also possibly more exposed to prior-art challenges.
- **US11804896** (92 words): sending millimeter-wave signals across a rotary joint into a dielectric waveguide cable aligned with the rotation axis.
- **US10967856** (95 words): sending device-discovery radio signals on two or more channels, recognizing a pedestrian from the responses, and controlling the vehicle accordingly.

**By cluster and family**

The strongest issued claims are in the sensor-as-channel cluster (three of its six issued patents rated Broad) and the rotary-link cluster (three Broad out of 14 issued, but also three Narrow). In the rotary-link cluster, the broad continuations survive while older, narrower or superseded filings lapsed. Telematics claims are mostly moderate and tied to specific hardware layouts; the one broad claim (US11848487) is the method-level continuation. Most families show continuations broadening their parents' claims, a sign the families are being actively developed rather than just maintained:

| Family | Filings (filed) | Shortest independent claim, in filing order | Direction |
|---|---|---|---|
| Multi-probe rotary link | 3 (2016–2018) | 101w → 73w → 150w | Broadened, then narrowed |
| Optical ring-beam rotary link | 3 (2016–2019) | 250w → 168w (lapsed) → 166w (lapsed) | Broadened, but both continuations lapsed; the narrow parent remains |
| Bearing-waveguide rotary joint | 4 (2017–2023) | 406w (lapsed) → 193w → 125w → 131w | Broadened sharply, then split into radar and lidar versions |
| Dielectric waveguide cable rotary link | 3 (2019–2021) | 175w (lapsed) → 144w (lapsed) → 92w | Broadening; the two older patents lapsed |
| OFDM rotary data link | 2 (2020–2024) | 277w → pending | Pending continuation |
| Telematics unit, cellular | 2 (2020–2022) | 179w → 143w | Broadened slightly; continuation centers on antenna layout |
| Telematics unit, Bluetooth | 2 (2020–2022) | 88w → 88w | Same length; continuation claims a broader positioning method |
| Pedestrian radio detection | 3 (2016–2021) | 185w → 95w → 121w | Broadened, then added motion data |
| Lidar-based communication | 4 (2019–2025) | 216w → 106w → 74w → pending | Broadening; pending continuation |
| Antenna on charger | 2 (2021–2025) | 180w → pending | Pending continuation |
| Dual circular polarization antenna | 3 (2021–2025) | 167w → 111w → pending | Broadened; pending continuation |


**Caveats:** international filing depth, maintenance-fee status beyond the five lapses noted, and litigation history are not yet included.

### Coverage: issued patents vs. pending applications

| Stage | Visible? | Waymo (in scope) | Tesla (in scope) |
|---|---|---|---|
| Issued patent | Yes | 29 (5 lapsed) | 5 |
| Published application (pending) | Yes | 5 | 0 |
| Published application (abandoned) | Yes, excluded | 6 among the candidates, including a 2024 pedestrian-radio continuation | 2 among the candidates, including an "antenna system and Wi-Fi router" application (2020) |
| Unpublished nonprovisional | No | Not visible (one abandoned, unpublished 2013 pedestrian-radio filing appears in records) | Not visible (one docketed 2025 wireless-charging filing) |
| Provisional | Title only, once claimed | 3 among the candidates (2015–2020), all already followed by published filings | 14 among the candidates (2012–2025), 5 of them on wireless charging |
| Foreign / PCT | Partly | 3 PCT records among the candidates | 6 PCT records among the candidates |

No patent-count disclosure was available for comparison. Waymo is a private Alphabet subsidiary and publishes no patent counts, and this run didn't find a count in Tesla's 10-K. Recent filings are under-counted by construction. Waymo's three visible provisionals (2015, 2019 and 2020) were all followed by the published filings analyzed here, so they give no hint of upcoming work. Tesla's provisional titles show where its recent wireless filing is going: all five of its visible provisionals from 2023–2025 concern wireless vehicle charging, which is out of scope here.

| Filed | Company | Provisional title (most recent) | Published follow-on? |
|---|---|---|---|
| 2025-03 | Tesla | Object detection in wireless charging | Yes (US20260299157A1) |
| 2024-09 | Tesla | Dynamic adjustment for wireless charging coupling coefficients | Yes (US20260070449A1) |
| 2024-05 | Tesla | Switch configuration control for wireless charging circuits | Yes (US20250373083A1) |
| 2021-08 | Tesla | Vehicle data communication management based on multi-part network interactions | Yes (US12756709) |
| 2020-12 | Waymo | Antenna on charger infrastructure | Yes (US12403790) |
| 2019-12 | Waymo | Systems and methods for data communication via a rotary link | Yes (US12216231) |

### Tesla: scale and momentum

| Year | Waymo | Tesla |
|---|---|---|
| 2007 | 0 | 1 |
| 2012 | 0 | 2 |
| 2015 | 1 | 0 |
| 2016 | 3 | 0 |
| 2017 | 2 | 0 |
| 2018 | 1 | 0 |
| 2019 | 6 | 0 |
| 2020 | 4 | 0 |
| 2021 | 6 | 0 |
| 2022 | 3 | 1 |
| 2023 | 3 | 1 |
| 2024 | 2 | 0 |
| 2025 * | 3 | 0 |

Years with no in-scope filings by either company are omitted. \* Incomplete window.


<!--CHART2-->

*In-scope filings per year by filing date. The shaded area (about June 2025 onward) is incomplete for both companies.*

**Scale.** In vehicular wireless communication, Waymo's visible portfolio is roughly seven times Tesla's (34 filings against 5), and Waymo has kept filing every year since 2015, while Tesla's in-scope filings come in two bursts, 2007–2012 and 2022–2023. Tesla is known for filing relatively few patents, and its 2014 pledge not to enforce patents against good-faith users lowers the payoff from filing. So the gap says more about filing strategy than about engineering capability. Also, this search relied on title keywords, and Tesla filings with less obvious titles may be missed.

**Momentum and what it suggests.** Waymo has eight in-scope filings from 2023–2025 (five still pending), while Tesla has two from 2022–2023 and none pending. Both are large companies, so these are trends within the subject area, not strategy. Still, Tesla's visible recent wireless activity is concentrated in wireless charging (excluded here), and its communications-titled filings are mostly wired networks: battery-module communication, a TDMA Ethernet/CAN vehicle network and on-chip interconnects. 

