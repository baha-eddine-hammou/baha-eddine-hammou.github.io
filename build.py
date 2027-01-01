"""Builds the whole site. Edit the content below, then run:  python build.py

Photos are picked up automatically:
  assets/projects/<slug>/1.jpg, 2.jpg ...   the first one opens the project's page; PLAN places the others
                                            (describe them in the project's alts=[...])
  assets/highlights/<slug>.jpg              replaces the icon on that award
  assets/highlights/<slug>-2.jpg            second and third (-3) photos on its details page (alt2='...', alt3='...')
                                            (describe it in the highlight's alt='...')
"""
import html
import json
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
NAME = 'Baha eddine Hammou'
EMAIL = 'bahaeddinehammou@gmail.com'
GH = 'https://github.com/baha-eddine-hammou'
LINKEDIN = 'https://www.linkedin.com/in/baha-eddine-hammou'
SITE = 'https://baha-eddine-hammou.github.io/'

# ------------------------------------------------------------------ projects
# video: ('video:assets/video/name.mp4', 'description') needs a cover image name.jpg beside it
# clip: (path without .mp4, description) a short silent loop shown on the cards, needs a cover image .jpg beside it
# did / wrong: my own part, and what went wrong; both optional
# diagram: columns of boxes ("Title|subtitle"); links: labels between columns
PROJECTS = [
 dict(slug='hydrofirma', title='Hydrofirma', cats=['IoT', 'AI'], featured=True, meta='Orange Digital Center, 2025',
  role='Project and team lead', figures=[('4', 'prizes and finals, national and international'), ('7', 'people on the team'), ('0', 'internet needed on the farm')],
  short='A smart hydroponic farm: ESP32 units measure and control each room, and report to a Raspberry Pi hub over long-range LoRa radio.',
  tags=['ESP32', 'Raspberry Pi', 'LoRa', 'MQTT', 'Node-RED', 'C++', 'Computer vision'],
  alts=['Hydrofirma room unit prototype: a white 3D-printed case with two pumps on the front, a pH board, an ultrasonic sensor and wiring under a clear lid'],
  diagram=[['Room unit|ESP32', 'Room unit|ESP32'], ['Central hub|Raspberry Pi'], ['Dashboard|Node-RED']], links_txt=['LoRa', 'MQTT'],
  media=[('assets/figures/hydrofirma-logo.webp', 'Hydrofirma logo, a seedling growing in a drop of water')],
  about=['Hydrofirma began as my <b>end-of-studies project at Orange Digital Center</b>. Farms in dry, remote areas often have no reliable internet, so the design does not depend on it.',
         'ESP32 room units read and calibrate the sensors and run in manual or automatic mode, scheduled with TaskScheduler. They talk to a Raspberry Pi hub over <b>LoRa P2P</b>. The hub passes the data to a Node-RED dashboard over MQTT and logs it to CSV.',
         'I then took Hydrofirma further with a team of seven. It placed <b>3rd at the IEEE R8 SYP Hackathon, Orange\'s Challenge PFE 2025 and the TSYP 13 P2E Challenge</b>, and was a finalist at TN2056. The competition version adds an optional camera module that checks leaves for early signs of disease.'],
  did=['For my end-of-studies project, I built the first version: the room unit and its 3D-printed case, the program that runs it, the radio link and the hub. I now <b>lead the team of seven</b> that takes it further.'],
  links=[('Visit website', 'https://hydrofirma-launchpad.vercel.app/'), ('Source code', GH + '/P2E-Challenge-TSYP-13')]),
 dict(slug='cabinguard', title='CabinGuard-ADI', cats=['AI', 'Embedded'], featured=True, meta='IEEE VTS TSYP14, 2026',
  role='Project lead', figures=[('79/80', 'fainting episodes detected'), ('0', 'false stops in 22.2 h of driving data'), ('140/140', 'fault and attack tests passed')],
  mini='Notices when a driver faints or has a seizure, then stops the car safely.',
  short='An in-cabin system that notices when a driver faints or has a seizure, then brings the car to a safe stop through authenticated CAN commands.',
  tags=['Python', 'ESP32', 'CAN', 'Sensor fusion', 'Machine learning', 'MATLAB/Simulink', 'Cryptography'],
  alts=['3D concept render of the CabinGuard bench: driver seat with sensors, steering wheel, two ESP32 nodes on a CAN bus, laptop and phone',
        'CabinGuard electronics on the bench: two breadboards with force sensors, a potentiometer and a motion sensor, wired to ESP32 boards'],
  media=[('video:assets/video/cabinguard.mp4', 'Two-minute demo video: a forged brake command is rejected, then a simulated fainting episode ends in a safe stop and an emergency message'),
         ('assets/figures/cabinguard-dashboard.webp', 'CabinGuard dashboard during a simulated seizure, with the car braking toward the hard shoulder'),
         ('assets/figures/cabinguard-architecture.webp', 'Architecture diagram from sensors to fusion, safe-stop logic and the CAN gateway'),
         ('assets/figures/cabinguard-fault-matrix.webp', 'Fault and attack matrix with 140 of 140 runs passed')],
  about=['CabinGuard-ADI watches for <b>sudden driver incapacitation</b>. A steering-column camera, a headrest motion sensor and ESP32 seat and wheel sensors each give their own evidence about the state of the driver.',
         'No single sensor can trigger a manoeuvre: two of them must agree for 2 seconds. When they do, the system alerts the driver, brakes and stops the car, using a <b>CAN command the gateway accepts only if it is authenticated</b>. It also sends an encrypted message to the emergency centre.',
         'It detected <b>79 of 80 fainting episodes</b> with 0 false stops in 22.2 h of driving data, and passed all 140 fault and attack tests. That evaluation used public datasets with some sensor channels modelled.',
         'On the bench, the gateway <b>rejected all 265 attack frames sent over a real CAN bus</b>. With one actor, the system detected 5 of 6 simulated faints and 4 of 5 simulated seizures. It has not been tested in a vehicle.'],
  did=['I <b>led the project and built the system</b>: the electronics on the bench, the detection software and the checks that protect the brake command.'],
  links=[('Live demo', 'https://baha-eddine-hammou.github.io/Cabin_Guard_TSYP14/'), ('Source code', GH + '/Cabin_Guard_TSYP14')]),
 dict(slug='ball-balancing-table', title='Ball Balancing Table', cats=['Embedded', 'IoT'], featured=True, clip=('assets/video/ball-table-loop', 'Silent clip of the real table tilting to keep a blue ball in the middle'), meta='ENSIT, 2024',
  role='Theory and MATLAB simulation', figures=[('4', 'controllers run on the real table'), ('4', 'people on the team')],
  mini='A camera watches the ball and the table tilts to keep it in place.',
  short='A table that tilts itself to keep a ball in place, using a camera, a Raspberry Pi, an STM32 and two servomotors.',
  tags=['MATLAB', 'Simulink', 'PID control', 'STM32', 'Raspberry Pi', 'OpenCV', 'ThingSpeak'],
  alts=['The finished ball balancing table: a blue ball on a white plate held by a centre pivot and two servomotors, with a camera and a Raspberry Pi mounted on an aluminium frame'],
  media=[('video:assets/video/ball-balancing-table.mp4', 'Project video, 2 minutes 24 seconds: the MATLAB simulation, the camera tracking the ball, the web page, the table in action and the team presenting its work'),
         ('assets/diagrams/ball-balancing-system.svg', 'System diagram: a camera above the table sends images to a Raspberry Pi 4 B, which finds the ball and sends its position to an STM32F4 that computes the tilt and drives the two servomotors. The Raspberry Pi also exchanges data with a web page through ThingSpeak'),
         ('assets/diagrams/ball-balancing-response.svg', 'Simulated ball position over three seconds: with a P controller the ball keeps swinging around the target, while with PD and PV controllers it settles in under a second')],
  about=['This was our <b>end-of-year project in the 2nd year of Electrical Engineering at ENSIT</b>. A camera watches the ball, and the table tilts to bring it back to where it should be.',
         'The plate rests on a centre pivot, and two servomotors tilt it. A camera above it films the ball, and a Raspberry Pi 4 B finds the ball in the image and sends its position to an <b>STM32F4</b>, which computes the tilt and drives the motors. We ran <b>all four controllers on the real table</b>. <b>ThingSpeak</b> links the table to a web page.',
         'I built it with Nizar Hamza (Raspberry Pi programming and mechanical design), Haifa Achir (image processing) and Tasnim Chourabi (web interface). It was supervised by Mr. Abdou Zaafouri and evaluated by Mr. Fethi Farhani.'],
  did=['I did the <b>theoretical study and the MATLAB simulation</b>. I modelled the ball, the table and the servomotors, then compared P, PD, PV and PID controllers in Simulink before the build.'],
  wrong=['The simplest controller was not enough. In simulation, <b>a P controller alone left the ball swinging around the target</b>. PD and PV controllers, which also react to how fast the ball moves, brought it to rest in under a second.'],
  links=[('Source code', 'https://github.com/nizarhamza/ball_balancing_table'), ('LinkedIn post', 'https://www.linkedin.com/posts/baha-eddine-hammou_project-collaboration-webdevelopment-ugcPost-7203098306560851968-cLar/')]),
 dict(slug='edge-ai-stm32', title='Edge AI on STM32', cats=['AI', 'Embedded'], meta='STM32F407, 2025',
  role='', figures=[('900 KB', 'final model size'), ('3', 'routes tried to fit the chip'), ('24 h', 'challenge hosted by ACTIA')],
  short='Shrinking a language model until it fits on a microcontroller that reads the temperature and gives advice.',
  tags=['STM32', 'TensorFlow Lite', 'STM32Cube.AI', 'Python', 'Quantization', 'Distillation'],
  diagram=[['Sensor|DS1621'], ['STM32F407|seq2seq, 900 KB'], ['Advice|2x16 LCD']], links_txt=['', ''],
  alts=['The STM32F4 Discovery board wired to a small blue LCD that shows a temperature reading',
        'Schematic of the circuit: an STM32 connected to a DS1621 temperature sensor and a 2x16 LCD, with the language model running on the chip'],
  about=['I built this during a <b>24-hour challenge hosted by ACTIA Engineering Services</b>, on edge AI for diagnostics. The goal was to run a language model directly on an STM32F407 microcontroller. It reads a DS1621 temperature sensor and recommends heating, cooling or no change on a small LCD.',
         'The project was supervised by Mrs. Ibtissem Malouche.'],
  did=['I tried three ways to make a language model small enough, all in Python with TensorFlow Lite: shrinking T5-small with knowledge distillation, quantizing MobileBERT, and training my own small model. <b>The custom sequence-to-sequence model came down to about 900 KB</b>, small enough for the chip.'],
  wrong=['<b>The first two models did not fit.</b> T5-small stayed too big, and MobileBERT gave better results but still exceeded the memory.',
         'Moving the third one onto the chip was the hardest part. TensorFlow Lite kept changing, header files were missing, and STM32Cube.AI added its own problems. The result did not fully meet my expectations, but it taught me that <b>memory, more than accuracy, decides which model can run at the edge</b>.'],
  links=[('Source code', GH + '/Data-Management-Systems-with-STM32-and-LLM')]),
 dict(slug='can-monitoring', title='Vehicle Monitoring over CAN', cats=['Embedded', 'IoT'], meta='ENSIT, 2024',
  role='', figures=[('3', 'STM32 nodes on one CAN bus'), ('30%+', 'less power used when inactive')],
  short='Three STM32 nodes share voltage and temperature readings over a CAN bus, then send them to the cloud over GSM.',
  tags=['STM32', 'CAN', 'GSM', 'ThingSpeak', 'Low power', 'Embedded C'],
  diagram=[['Node 1|STM32', 'Node 2|STM32', 'Node 3|STM32'], ['GSM module|mobile network'], ['ThingSpeak|cloud logging']], links_txt=['CAN', ''],
  about=['This system monitors a vehicle remotely, in real time. <b>Three STM32 nodes on a CAN bus</b> sample voltage and temperature and exchange the readings.',
         'The data goes to the ThingSpeak cloud through a GSM module, where it can be followed live and logged.',
         'When the vehicle is inactive, the real-time clock drives a low-power sleep mode.'],
  did=['I built the <b>communication between the three STM32 boards</b> over CAN and connected the GSM module that sends the data to the cloud. I also added the sleep mode, which <b>cut power consumption by over 30%</b>.'], links=[]),
 dict(slug='fan-robot', title='Fan Controller and Robot', cats=['Embedded', 'IoT'], meta='STM32F4, 2024',
  role='STM32F4 programming', figures=[('2', 'STM32F4 systems working together'), ('3', 'fans controlled'), ('4', 'motors on the robot')],
  short='A fan controller passes its readings over Bluetooth to a four-motor robot, which relays them to the cloud.',
  tags=['Embedded C', 'STM32', 'PWM', 'Bluetooth', 'ESP8266', 'USART', 'EXTI', 'ThingSpeak'],
  alts=['The fan controller: three fans, two red motor driver boards and a breadboard with potentiometers'],
  media=[('assets/diagrams/fan-controller-wiring.svg', 'Wiring diagram: three potentiometers feed an STM32F4 that drives three fans through two motor drivers and sends readings over Bluetooth to a phone and to a robot, which uploads them to ThingSpeak over Wi-Fi'),
         ('video:assets/video/fan-controller.mp4', '42-second demo video: turning the potentiometers changes the fans, and the readings appear live on a phone over Bluetooth')],
  about=['My <b>first embedded systems project</b> grew into two STM32F4 systems that work as one connected setup.',
         'The first controls the speed of three fans from three potentiometers. The potentiometer readings go to a phone through a Bluetooth module connected over USART.',
         'The second drives a four-motor robot. It receives the data from the fan hub and sends it to the <b>ThingSpeak cloud</b> through an ESP8266 Wi-Fi module.'],
  did=['I programmed the STM32F4 <b>at register level</b>, without a ready-made driver library: PWM to set the fan speeds, external interrupts (EXTI), and serial links (USART) to the wireless modules. A timer starts each potentiometer reading, and DMA stores it in memory without using the processor.'], links=[('LinkedIn post', 'https://www.linkedin.com/posts/baha-eddine-hammou_thrilled-to-share-my-first-embedded-systems-ugcPost-7164369594462285824-u0et/')]),
 dict(slug='lumilearn', title='LumiLearn', cats=['IoT', 'Embedded'], featured=True, meta='Siliana, Tunisia',
  role='Project co-lead', figures=[('25+', 'users supported by the local Wi-Fi'), ('180', 'quiz questions'), ('3', 'languages: Arabic, French and English')],
  short='A solar-powered learning hub that serves lessons over local Wi-Fi to a rural school with no grid power or internet.',
  tags=['Raspberry Pi', 'Wi-Fi hotspot', 'Solar power', 'Offline first'],
  alts=['LumiLearn website home page, with a welcome message, a search box and links to audio books, stories, courses, quizzes and games',
        'Two solar panels on the school roof in Siliana, with a team member fixing the mount', 'Solar inverter and electrical protection boxes on a wall in the school',
        'LumiLearn games page with a math puzzle and a memory card game',
        '3D render of the LumiLearn prototype: a solar panel, a power unit and a small screen'],
  about=['LumiLearn brings digital lessons to <b>Sidi Moualla Primary School in rural Siliana, which has neither grid power nor internet</b>.',
         'A Raspberry Pi 5 stores the learning material and shares it through its own Wi-Fi hotspot, and the whole hub runs on solar power. During the installation, children and teachers tried its games, quizzes, books and audio lessons on tablets.',
         'It was built by a team of students from ENSIT and ENSI. It reached the <b>Top 3 at Tech4Good Tunisia-Lebanon</b>, and then secured the Tech4Good funding that turned the idea into a working installation.'],
  did=['I <b>co-led the project with Moez Soltani</b>, from the competition to the installation at the school. I also worked on the Raspberry Pi server that shares the lessons over its own Wi-Fi.'],
  wrong=["The Raspberry Pi's own Wi-Fi was limited, so we <b>added a router</b> to reach further and serve more users."],
  links=[('Visit website', 'https://ensit.ieee.tn/chapters/cs/cs-game/Lumilearn-version-finale-lumilearn/Lumilearn-version-finale-lumilearn/public/apropos_en.html')]),
 dict(slug='waste-robots', title='Waste Collection Drone and Robot', cats=['AI', 'Embedded'], meta='TSYP 12, 2024',
  role='Research and design', figures=[('4th', 'place at TSYP 12'), ('772', 'drone photos in the training dataset'), ('10', 'routes planned in one simulated run')],
  short='Two prototypes designed to work together: a drone spots waste from the air, and a ground robot drives there, picks it up and sorts it.',
  tags=['YOLOv8', 'Jetson Nano', 'Computer vision', 'Genetic algorithm', 'SLAM', 'GPS'],
  diagram=[['Drone|finds the waste'], ['Cloud|plans the routes'], ['Ground robot|collects and sorts']], links_txt=['position', 'route'],
  alts=['3D model of the ground robot: a four-wheeled base with a robotic arm, a camera and red, yellow and green sorting bins',
        'A webcam test of the detection software, with boxes drawn around the objects it recognises on a computer screen',
        'Plot of the routes planned for ten vehicles, each leaving a central depot and coming back to it',
        'The project poster shown at TSYP 12, titled Climate Action through Robotics'],
  about=['This was our answer to the <b>"Climate Action through Robotics" challenge at TSYP 12</b>. Many people still collect rubbish by hand, which puts their health at risk, and the trucks that follow them burn fuel. Our solution is a drone and a ground robot that share the work.',
         'The drone spots the waste and sends its position to the cloud, which plans the routes. A robot then drives there, picks the waste up with its arm and sorts it. <b>GPS brings the robot close, and SLAM guides it</b> around obstacles for the last metres. Batteries charged from solar and other clean energy power the system.',
         'The team built prototypes of the drone and the robot. For the software, a <b>YOLOv8 detector trained on the public UAVWaste drone photos ran on a Jetson Nano</b>, and a genetic algorithm planned the routes of a robot fleet. The first picture is the 3D model of the robot.'],
  did=['I did the <b>research and the design of the solution</b>, then pitched it at TSYP 12.'], links=[]),
 dict(slug='cx-pulse', title='CX Pulse', cats=['AI', 'Software'], meta='Orange AI Hackathon, 2026',
  role='Member of team ENSINOVA', figures=[('45', 'teams in the hackathon'), ('30+', 'contact reasons predicted'), ('0.48', 'PR-AUC for churn, cross-validated')],
  short='An app for telecom operators that shows which customers may leave, why they will call, and which network sites to fix first.',
  tags=['Python', 'XGBoost', 'LightGBM', 'CatBoost', 'FastAPI', 'scikit-learn', 'DuckDB', 'pandas', 'Leaflet', 'AWS'],
  alts=['CX Pulse title card with its map and customer screens, using invented demo data',
        'Map of Tunisia with network sites coloured by quality of experience, using invented demo data',
        'CX Pulse assistant ranking the sites to fix first and citing its source, using invented demo data'],
  about=['Telecom operators often see churn, support contacts and network quality in separate tools. CX Pulse brings them together. I built it with team ENSINOVA at the <b>Orange AI Hackathon 2026, among 45 teams</b>.',
         '<b>Churn prediction</b> uses gradient boosting on monthly customer history, where few customers leave. CatBoost reached a cross-validated PR-AUC of 0.48.',
         '<b>Next contact reason</b> is a classifier with more than 30 classes that blends XGBoost and LightGBM. Its weighted F1 was 0.372 in cross-validation and 0.370 on the public leaderboard, so the offline test could be trusted.',
         '<b>Quality of experience</b> is an open formula from 0 to 100, built from call and data-session measurements.',
         'The web app has a map, a customer view, ranked actions and an assistant that <b>answers only from computed results and cites its source</b>. The screens shown here use invented demo data.'],
  wrong=['<b>Our first experience score barely explained why customers leave</b>: its correlation with churn was only 0.05. We tested each measurement on its own, kept the useful ones and weighted them using the public leaderboard. The correlation rose to 0.29.',
         'The lesson: when a service fails can matter more than how often.'], links=[]),
 dict(slug='life-saver', title='Life Saver Chatbot', cats=['Software'], meta='Hexabot plugin, 2024',
  role='Plugin development', figures=[('3', 'paths: danger, shelter, contacts'), ('2', 'people on the team')],
  short='A hackathon prototype of a chatbot that warns people about dangerous weather and guides them to help.',
  tags=['TypeScript', 'Hexabot', 'Weather API', 'Docker'],
  media=[('assets/figures/life-saver-workflow.webp', 'Life Saver conversation flow in the Hexabot visual editor')],
  about=['Life Saver is a chatbot for people caught in <b>extreme weather</b>. The conversation offers three paths: check for danger, find shelter and reach emergency contacts.',
         'It runs on the open-source Hexabot platform. A <b>custom TypeScript plugin</b> reads temperature and wind from a live weather service, then the chatbot replies with a warning or an all-clear.',
         'It is a prototype, and its weather check currently uses one fixed test location. Built with Molka Weslati.'],
  did=['I developed the <b>TypeScript plugin</b> that checks the weather.'],
  links=[('Source code', GH + '/Life_Saver_Hexabot_Plugin')]),
 dict(slug='network-coverage', title='Mobile Network Coverage', cats=['Software'], meta='Get Wireless, 2024',
  role='Engineering intern', figures=[('3', 'Python scripts, from Excel to map'), ('100%', 'open-source tools')],
  short='Python scripts that turn field measurements into colour-coded coverage maps in QGIS.',
  tags=['Python', 'QGIS', 'pandas', 'Mapping'],
  media=[('crop:assets/figures/network-coverage-map.webp', 'Road map with measurement points coloured green for good signal and red for poor signal')],
  about=['During my internship at Get Wireless I <b>automated the analysis of mobile coverage quality</b>, using only open-source tools.',
         'One script converts the raw Excel measurements, a second builds the base map of Tunisia in QGIS, and a third places every measurement on it. Each point is coloured by comparing its signal level with a threshold.',
         'The result is a map and report that show <b>where coverage is good and where it is not</b>.'],
  links=[('Source code', GH + '/Automating-the-analysis-of-mobile-network-coverage-quality-with-Python-and-QGIS')]),
]

# ---------------------------------------------------------------- highlights
HIGHLIGHTS = [  # shown in this order; the first two are also on the home page
 dict(slug='wie-award', pos='50% 32%', alt='Baha eddine Hammou holding the IEEE Region 8 WIE Student Affinity Group of the Year plaque', title='Affinity Group of the Year', org='IEEE WIE Student Branch award, Region 8', when='2024', cat='IEEE', icon='trophy',
  text='As Vice Chair, I led the committee that won this award. Our STEM outreach reached 200+ young students in Tunisia.', tags=['Leadership', 'STEM outreach'],
  facts=[('Awarded to', 'IEEE ENSIT WIE Student Affinity Group'), ('My role', 'Vice Chair, 2022 - 2024'), ('Region', 'Europe, Middle East and Africa')],
  about=['The IEEE ENSIT Women in Engineering group was named the <b>2024 IEEE WIE Student Branch Affinity Group of the Year in Region 8</b>, which covers Europe, the Middle East and Africa. I was its Vice Chair and led the committee to the award.',
         'I also designed and led <b>WIEImpact</b>, funded by a 2024 IEEE Pre-University STEM Grant and featured by TryEngineering. With 32 volunteers, we worked with 160 students. The share who saw themselves as future engineers rose <b>from 20% to 82%</b>.']),
 dict(slug='syp-hackathon', alt='Baha eddine Hammou holding the third place certificate on stage with two other people', title='3rd Place', org='IEEE R8 SYP Hackathon', when='2026', cat='Hackathon', icon='medal',
  text='Awarded to Hydrofirma, our smart hydroponic farm.', tags=['IoT', 'LoRa', 'Agritech'], project='hydrofirma',
  links=[('See the official results', 'https://ieeer8.org/member-activities/humanitarian-activities/hum-details/r8-humanitarian-technologies-hackathon/')],
  facts=[('Project', 'Hydrofirma'), ('Team name', 'Aquafarmers'), ('My role', 'Project and team lead'), ('Certificate date', '23 July 2026')],
  about=['We took <b>3rd place in the 2026 IEEE Region 8 humanitarian technologies hackathon</b> with Hydrofirma, a smart hydroponic farm built for dry, remote areas.',
         'Farms in these places often have no reliable internet. Hydrofirma works without it: ESP32 units measure and control each room, and send their data to a Raspberry Pi hub over long-range LoRa radio.']),
 dict(slug='orange-pfe', pos='50% 27%', alt='Baha eddine Hammou on stage with the third place trophy and a cheque for 1,000 dinars from Challenge des PFE 2025', title='3rd Place', org="Orange's Challenge PFE", when='2025', cat='Challenge', icon='medal',
  text='A national award for my end-of-studies project at Orange Digital Center, which became Hydrofirma.', tags=['ESP32', 'Raspberry Pi'], project='hydrofirma',
  facts=[('Organised by', 'Orange Tunisia'), ('Edition', '2nd'), ('Prize', '1,000 Tunisian dinars'), ('Cheque date', '20 June 2025, Tunis')],
  about=['The Challenge PFE rewards end-of-studies projects by engineering students. I represented ENSIT and won <b>3rd place nationally</b>.',
         'My project was a connected system for hydroponic farms, built during my internship at Orange Digital Center. ESP32 room units control the farm, talk to a Raspberry Pi hub over LoRa and show their data live on a Node-RED dashboard.',
         'I later took it further with a team, under the name Hydrofirma.']),
 dict(slug='unesco-ambassador', pos='50% 87%', alt='Flyer of the webinar Connecting Communities to Sustainable Water Technologies, with Baha eddine Hammou as moderator beside the two speakers', title='2nd Place', org='UNESCO Chair EDE Ambassadors 2026', when='2026', cat='Challenge', icon='medal',
  text='Silver medal as an ambassador for sustainable cities, in the programme the UNESCO Chair runs with IEEE SIGHT.', tags=['Sustainable cities', 'Water', 'Outreach'],
  links=[('Read the article (in French)', 'https://plumeseconomiques.com/fr/communique/la-chaire-unesco-ede-mobilise-les-chercheurs-et-ingenieurs-autour-des-defis-urbains-lies-au-nexus/')],
  facts=[('Awarded by', 'UNESCO Chair EDE, ENIT'), ('Partner', 'IEEE SIGHT'), ('My role', 'Ambassador'), ('Awarded at', 'ICSRC 2026, Tunis')],
  about=['The UNESCO Chair on water, waste and energy for sustainable cities chose its best ambassadors of 2026, and I won the <b>silver medal</b>. The results were announced at its international conference, ICSRC 2026, held in Tunis from 27 to 29 November.',
         'Ambassadors promote the Sustainable Development Goals at their universities. Among other activities, I moderated a webinar on sustainable water technologies with an environmental engineer and an electrical engineer.']),
 dict(slug='tsyp14', alt='Four team members outdoors at night, holding the IEEE VTS certificate made out to ENSIT', title='3rd Place', org='CABINGUARD-ADI Challenge, TSYP 14', when='2026', cat='Challenge', icon='medal',
  text='For CabinGuard-ADI, a system that brings a car to a safe stop when the driver faints or has a seizure.', tags=['Driver safety', 'Sensor fusion', 'CAN'], project='cabinguard',
  facts=[('Challenge', 'CABINGUARD-ADI'), ('Organised by', 'IEEE VTS and EMBS, Tunisia Section'), ('Team', 'IEEE VTS ENSIT'), ('My role', 'Project lead')],
  about=['Our project won <b>3rd place in the CABINGUARD-ADI challenge at TSYP 14</b>, during the first mandate of the IEEE VTS chapter at ENSIT. I built and led the project.',
         'A camera, a headrest motion sensor and ESP32 seat sensors watch the driver together. If two of them agree that the driver has lost control, the car stops safely. In tests on driving data, it detected <b>79 of 80 fainting episodes with 0 false stops in 22.2 hours</b>.']),
 dict(slug='darrel-chong', alt='Participants and organisers of Humanovators 1.0 in a group photo', title='Bronze Award', org='IEEE Darrel Chong Student Activity Award', when='2026', cat='IEEE', icon='trophy',
  text='Won by the IEEE ENSIT Student Branch for Humanovators 1.0, a social entrepreneurship event with 100+ attendees. I was its Event Manager.', tags=['Event management', 'Social entrepreneurship'],
  facts=[('Awarded to', 'IEEE ENSIT Student Branch'), ('Activity', 'Humanovators 1.0, 5 April 2025'), ('My role', 'Event Manager'), ('Attendance', '100+')],
  about=['The IEEE Darrel Chong award recognises student branch activities. Ours won <b>Bronze for Humanovators 1.0</b>, a social entrepreneurship event that turns social and environmental challenges into ideas for new ventures.',
         'I was the <b>Event Manager</b>. More than 100 people attended, and IEEE SIGHT featured the event. I then co-managed the second edition, Humanovators 2.0.']),
 dict(slug='tsyp-p2e', alt='Baha eddine Hammou and three teammates at the IEEE ENSIT stand, holding the third place certificate and a small display with plants and a Global Goals sign', alt2='The teams on stage at TSYP 13 for the SIGHT and TEMS/SSIT challenge winners announcement', alt3='Team selfie at the TSYP 13 ceremony with the P2E third place certificate', title='3rd Place', org='TSYP 13 P2E Challenge', when='2025', cat='Challenge', icon='medal',
  text='Hydrofirma again, this time presented as a full product with a business case.', tags=['Agritech', 'Pitching'], project='hydrofirma',
  facts=[('Challenge', 'P2E: Power To Empower'), ('Organised by', 'IEEE SIGHT and SSIT/TEMS, Tunisia Section'), ('Awarded to', 'IEEE ENSIT Student Branch'), ('Project', 'Hydrofirma'), ('My role', 'Project and team lead')],
  about=['Hydrofirma took <b>3rd place in the P2E Challenge at TSYP 13</b>. This time we had to present more than a prototype: a full product with a business case.',
         'The competition version also added an optional camera module that checks leaves for early signs of disease.']),
 dict(slug='tn2056', pos='50% 30%', alt='Baha eddine Hammou and a teammate on stage holding the TN 2056 certificate made out to ENSIT', alt2='All the TN 2056 teams on stage at the TSYP 13 winners announcement', title='Finalist', org='TN2056 Challenge', when='2025', cat='Challenge', icon='medal',
  text='Hydrofirma reached the final of this national innovation challenge.', tags=['Agritech', 'Pitching'], project='hydrofirma',
  links=[('Visit the challenge website', 'https://tn2056.ieee.tn/')],
  facts=[('Challenge', 'TN2056'), ('Announced at', 'TSYP 13'), ('Project', 'Hydrofirma'), ('My role', 'Project and team lead')],
  about=['Hydrofirma was a <b>finalist in the TN2056 challenge</b>, a national competition where students and engineers build solutions to real problems.',
         'We presented our smart hydroponic farm: units that measure and control each growing room, and report by long-range radio without needing the internet.']),
 dict(slug='tech4good-funding', alt='Two solar panels on the school roof in Siliana, with a team member fixing the mount', title='Project Funding', org='IEEE Tech4Good', when='2025', cat='IEEE', icon='sun',
  text='Awarded to build LumiLearn, our solar-powered offline learning hub, and install it in a rural school in Siliana.', tags=['Solar', 'Education'], project='lumilearn',
  facts=[('Awarded to', 'IEEE ENSIT SIGHT Group'), ('Project', 'LumiLearn'), ('My role', 'Project co-lead')],
  about=['After reaching the Tech4Good Tunisia-Lebanon final, we improved our proposal and applied again. This time we <b>won the IEEE Tech4Good funding to build LumiLearn</b>.',
         'It turned the idea into a working installation at Sidi Moualla Primary School in Siliana: solar panels on the roof, and a Raspberry Pi 5 that shares lessons over its own Wi-Fi.']),
 dict(slug='tech4good', pos='50% 0%', alt='Baha eddine Hammou on stage holding the finalist certificate and trophy, with two teammates', alt2='Certificate of Achievement and trophy naming the IEEE ENSIT SIGHT Group a finalist in the Tech4Good Lebanon/Tunisia Competition', title='Finalist', org='Tech4Good Tunisia-Lebanon', when='', year='2025', cat='Challenge', icon='sun',
  text='Our IEEE ENSIT SIGHT group reached the final with LumiLearn, a solar-powered offline learning hub for a rural school in Siliana.', tags=['Solar', 'Education'], project='lumilearn',
  facts=[('Awarded to', 'IEEE ENSIT SIGHT Group'), ('Project', 'LumiLearn'), ('My role', 'Project co-lead'), ('Deployed at', 'Sidi Moualla Primary School, Siliana')],
  about=['The IEEE ENSIT SIGHT group was <b>one of the three finalists in the IEEE Tech4Good Tunisia-Lebanon competition</b> with LumiLearn. We then improved the proposal, applied again and won the Tech4Good funding to build it.',
         'A Raspberry Pi 5 stores the lessons and shares them over its own Wi-Fi, and the whole hub runs on solar power. We installed it in a rural school that has neither grid power nor internet.']),
 dict(slug='sdc4', alt='Baha eddine Hammou on stage with nine other people in front of a screen reading 2nd Place', title='2nd Place', org='IEEE SIGHT Day Congress 4.0', when='2026', cat='Challenge', icon='medal',
  text='Won with the IEEE ENSIT SIGHT team in the Non-Technical Challenge.', tags=['Humanitarian tech', 'Teamwork'],
  facts=[('Challenge', 'Non-Technical Challenge'), ('Team', 'IEEE ENSIT SIGHT')],
  about=['Our IEEE ENSIT SIGHT team won <b>2nd place in the Non-Technical Challenge</b> at the fourth SIGHT Day Congress.',
         'SIGHT is the IEEE programme that uses technology to help communities. I founded the ENSIT group.']),
 dict(slug='tsyp12', pos='8% 50%', alt='Baha eddine Hammou on stage at TSYP 12 with the other challenge participants and organisers', alt2='Baha eddine Hammou in a yellow hoodie, pitching the project to a seated audience, with a drone on the table and the poster on the wall behind', alt3='Certificate of Achievement presented to ENSIT SB for 4th place in the TSYP 12 Technical Challenge, Climate Action through Robotics', title='4th Place', org='TSYP 12 Technical Challenge', when='2024', cat='Challenge', icon='medal',
  text='For a drone and a ground robot, built as prototypes, that find, collect and sort waste together.', tags=['Robotics', 'Climate action'], project='waste-robots',
  facts=[('Challenge', 'Climate Action through Robotics'), ('Organised by', 'IEEE PES, RAS and SIGHT, Tunisia Section'), ('Awarded to', 'IEEE ENSIT Student Branch'), ('My role', 'Research, design and pitch')],
  about=['Our IEEE ENSIT team took <b>4th place in the TSYP 12 Technical Challenge, "Climate Action through Robotics"</b>. I researched and designed the solution, then pitched it at the congress.',
         'In our solution, a drone spots waste from the air and a ground robot picks it up and sorts it, both running on clean energy. <b>We built a prototype of the drone and of the robot</b>, tested the detection software and simulated the routes.']),
 dict(slug='wie-r8', alt='Baha eddine Hammou on stage giving a keynote on WIE Region 8 opportunities', title='WIE Region 8 Collaborations', org='Corresponding Member, IEEE WIE Region 8', when='2025 - Present', cat='IEEE', icon='handshake',
  text='I lead the collaboration team, which has closed 14+ partnerships, and represented the region in Grenoble, Kraków and Budapest.', tags=['Partnerships', 'Team lead'],
  facts=[('My role', 'Corresponding Member, collaboration lead'), ('Region', 'Europe, Middle East and Africa'), ('Partnerships', '14+')],
  about=['I serve on the IEEE Women in Engineering committee for Region 8 and lead its collaboration team. We have closed <b>14+ partnerships</b> with IEEE groups and industry.',
         'I represented the region in Grenoble, Kraków and Budapest, co-led the WIE ideathon at RTSI 2025 and ran its workshop at TSYP 13. I also co-lead <b>WIEPreneur</b>, a podcast about women founders and leaders in technology.']),
 dict(slug='sight', pos='50% 0%', alt='Baha eddine Hammou at the IEEE ENSIT SIGHT stand, beside large red SIGHT letters', title='Founder, IEEE ENSIT SIGHT', org='Higher National Engineering School of Tunis', when='2024 - 2025', cat='IEEE', icon='hand-heart',
  text='I founded the SIGHT group at ENSIT, which brings engineering students to humanitarian projects.', tags=['Humanitarian tech', 'Volunteering'],
  links=[('Read the story on IEEE Region 8', 'https://ieeer8.org/member-activities/humanitarian-activities/hum-news-stories/recent-humanitarian-activities-across-region-8/')],
  facts=[('My role', 'Founder and Past Chair'), ('Recognition', 'SIGHT of the Month, April and May 2025')],
  about=['I founded the IEEE SIGHT group at ENSIT so that engineering students could work on <b>real humanitarian projects</b>, and chaired it from 2024 to 2025.',
         'In that time the group ran Humanovators, started LumiLearn, and was named SIGHT of the Month in April and May 2025. I represented it at IHTC 2025 and PowerAfrica 2025. As past chair, I mentored the team that took 2nd place in its TSYP 14 challenge.',
         'With IEEE WIE ENSIT and the Tunisian Red Crescent, we also ran a first aid and sustainability day for <b>more than 150 pupils</b> in three primary schools. I co-wrote the story about it for IEEE Region 8.']),
]

CERTS = [('TOEIC, C1 Level', 'English proficiency', 'toeic.png'), ('Fundamentals of Deep Learning', 'NVIDIA', 'nvidia.svg'), ('Azure AI Fundamentals', 'Microsoft', 'microsoft.svg')]

# Logos: si = Simple Icons, dev = Devicon, ph = Phosphor
SKILLS = {
 'Programming': [('si:c', 'C'), ('si:cplusplus', 'C++'), ('si:python', 'Python'), ('dev:matlab', 'MATLAB / Simulink'), ('ph:wave-square', 'VHDL'), ('si:arm', 'ARM Assembly')],
 'Embedded and Tools': [('si:stmicroelectronics', 'STM32 / CubeMX'), ('ph:timer', 'FreeRTOS'), ('si:espressif', 'ESP32'), ('si:raspberrypi', 'Raspberry Pi'), ('si:ros', 'ROS 2'), ('si:kicad', 'KiCad'), ('si:labview', 'LabVIEW'), ('si:git', 'Git')],
 'Protocols': [('ph:car-profile', 'CAN'), ('ph:tree-structure', 'I2C'), ('ph:arrows-left-right', 'SPI'), ('ph:plugs-connected', 'UART'), ('ph:broadcast', 'LoRa'), ('si:mqtt', 'MQTT'), ('si:bluetooth', 'Bluetooth'), ('ph:wifi-high', 'Wi-Fi')],
}
LANGUAGES = [('English', 'C1'), ('French', 'Bilingual'), ('Arabic', 'Native')]

JOBS = [
 dict(org='Orange Digital Center', logo='orange.svg', place='Lac 1, Tunis', title='IoT System for Hydroponic Farms', when='Feb 2025 - Jun 2025', role='Engineering intern, end-of-studies project',
  points=['Designed a modular architecture of ESP32 room units linked to a Raspberry Pi hub over LoRa P2P.', 'Implemented sensor acquisition and calibration with TaskScheduler, in manual and automatic modes.', 'Built a Node-RED dashboard for real-time monitoring over MQTT, with CSV data logging.', 'Took it further as Hydrofirma: 3rd at an international IEEE hackathon, 3rd in two national challenges and finalist at TN2056.'],
  tags=['ESP32', 'Raspberry Pi', 'LoRa', 'MQTT', 'Node-RED'], project='hydrofirma'),
 dict(org='Get Wireless', logo='get-wireless.svg', place='El Kram, Tunis', title='Mobile Network Coverage Analysis', when='Jul 2024 - Aug 2024', role='Engineering intern',
  points=['Automated coverage-quality analysis and reporting in Python and QGIS, using open-source tools.'], tags=['Python', 'QGIS'], project='network-coverage'),
 dict(org='IEEE Tunisia Section', logo='ieee-tunisia.png', place='Remote', title='Machine Learning for Invoice Processing', when='Jul 2023 - Aug 2023', role='Summer intern, Machine Learning team',
  points=['Contributed to a machine learning solution that reads invoices with computer vision and character recognition, for the Section\'s accounting platform.',
          'Labelled, sorted and annotated invoice data for computer vision.',
          'Built a practical foundation in feature extraction and machine learning on a real problem.',
          'The Section\'s Technical Activities Committee has since launched the project as IEEE Tunisia Invoice Check, a free tool that lets members check an invoice before submitting it.'],
  tags=['Machine learning', 'Computer vision', 'OCR', 'Data annotation'], link=('Open Invoice Check', 'https://invoice.ieee.tn')),
]

# ================================================================== helpers
BY = {p['slug']: p for p in PROJECTS}
PHOTO = ('.jpg', '.jpeg', '.png', '.webp')
e = escape
ph = lambda n: f'<i class="ph ph-{n}" aria-hidden="true"></i>'
tags = lambda ts: '<p class="tags">' + ''.join(f'<span>{e(t)}</span>' for t in ts) + '</p>'
ext = 'target="_blank" rel="noopener"'

def icon(ref):
    kind, n = ref.split(':')
    if kind == 'ph': return ph(n)
    url = f'assets/icons/{n}.svg'
    return f'<i class="logo-i" style="--i:url({url})" aria-hidden="true"></i>'

PARTS = [('Raspberry', '#25753f'), ('STM32', '#1d4f91'), ('ESP32', '#26323f'), ('GSM', '#a8480f'), ('ThingSpeak', '#0f7285'), ('Node-RED', '#8f2424'), ('XGBoost', '#1d4f91')]
WIRES = {'LoRa': ('#d2691e', ' stroke-dasharray="4 13"'), 'MQTT': ('#1f5fbf', ''), 'CAN': ('#2c8a4b', '')}

def diagram(p):
    """Draws the project's system diagram as an SVG file: parts joined by coloured wires on squared paper."""
    cols, W, H, BW, BH = p['diagram'], 1200, 750, 278, 140
    gap = (W - 110 - BW * len(cols)) / (len(cols) - 1)
    pos = [[(55 + i * (BW + gap), H / 2 - BH / 2 + (j - (len(c) - 1) / 2) * 205) for j in range(len(c))] for i, c in enumerate(cols)]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Segoe UI,Roboto,Helvetica,Arial,sans-serif" text-anchor="middle"><defs><pattern id="p" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="#e6ebf1"/></pattern></defs><rect width="{W}" height="{H}" fill="#fbfcfe"/><rect width="{W}" height="{H}" fill="url(#p)"/>']
    for i, name in enumerate(p['links_txt']):
        color, dash = WIRES.get(name, ('#4a5462', ''))
        x, x2, y2 = pos[i][0][0] + BW, pos[i + 1][0][0], pos[i + 1][0][1] + BH / 2
        mid = x + gap / 2
        for _, y in pos[i]:
            o.append(f'<path d="M{x:.0f} {y + BH / 2:.0f}H{mid:.0f}V{y2:.0f}H{x2 - 20:.0f}" fill="none" stroke="{color}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"{dash}/>')
        o.append(f'<path d="M{x2 - 3:.0f} {y2:.0f}l-24 -13v26z" fill="{color}"/>')
        if name: o.append(f'<text x="{mid:.0f}" y="{pos[i][0][1] + BH / 2 - 22:.0f}" font-size="30" font-weight="700" fill="{color}">{e(name)}</text>')
    for c, ps in zip(cols, pos):
        for t, (x, y) in zip(c, ps):
            a, b = t.split('|')
            fill = next((v for k, v in PARTS if k in t), '#fff')
            ink, soft, edge = ('#24303f', '#4a5462', '#8a97a8') if fill == '#fff' else ('#fff', '#fff', fill)
            pins = ''.join(f'<rect x="{x + 26 + k * 32:.0f}" y="{y + dy:.0f}" width="14" height="12" fill="#aab4c2"/>' for k in range(8) for dy in (-10, BH - 2)) if fill != '#fff' else ''
            o.append(f'{pins}<rect x="{x:.0f}" y="{y:.0f}" width="{BW}" height="{BH}" rx="8" fill="{fill}" stroke="{edge}" stroke-width="3"/><text x="{x + BW / 2:.0f}" y="{y + 64:.0f}" font-size="35" font-weight="700" fill="{ink}">{e(a)}</text><text x="{x + BW / 2:.0f}" y="{y + 104:.0f}" font-size="27" fill="{soft}">{e(b)}</text>')
    f = ROOT / f'assets/diagrams/{p["slug"]}.svg'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(''.join(o) + '</svg>', encoding='utf8')
    return f'assets/diagrams/{p["slug"]}.svg', f'System diagram of {p["title"]}'

def media(p):
    d = ROOT / 'assets/projects' / p['slug']
    own = [(f'assets/projects/{p["slug"]}/{f.name}', dict(enumerate(p.get('alts', []), 1)).get(i, f'{p["title"]}, photo {i}')) for i, f in enumerate(sorted(x for x in d.glob('*') if x.suffix.lower() in PHOTO), 1)] if d.exists() else []
    return own + ([diagram(p)] if p.get('diagram') else []) + p.get('media', [])

src = lambda s, r: s if s.startswith('http') else r + s

def small(path):
    """A light copy of a photo for cards, made once with Pillow. Without Pillow the original is used."""
    f, out = ROOT / path, ROOT / 'assets/thumbs' / (path.removeprefix('assets/').rsplit('.', 1)[0].replace('/', '-') + '.webp')
    if f.suffix.lower() not in PHOTO: return path
    if not out.exists() or out.stat().st_mtime < f.stat().st_mtime:
        try: from PIL import Image
        except ImportError: return path
        img = Image.open(f)
        if img.width <= 800: return path
        out.parent.mkdir(exist_ok=True)
        img.thumbnail((800, 1600)); img.save(out, quality=80, method=6)
    return out.relative_to(ROOT).as_posix()

def picture(m, r, lazy=True):
    s, alt = m
    crop = s.startswith('crop:')
    return f'<span class="shot{" crop" if crop else ""}"><img src="{src(s[5:] if crop else small(s), r)}" alt="{e(alt)}" width="1200" height="750"{" loading=lazy" if lazy else ""}></span>'

def cover(p, r):
    """The picture on a project card: a short silent loop if there is one, else the first photo."""
    if not p.get('clip'): return picture(p['media_all'][0], r)
    f, alt = p['clip']
    return f'<span class="shot"><video class="clip" muted loop playsinline preload="none" poster="{r}{f}.jpg" width="820" height="512" aria-label="{e(alt)}"><source src="{r}{f}.mp4" type="video/mp4"></video></span>'

def project_card(p, r, cls='pcard', lvl='h2'):
    feat = '<span class="badge">Featured</span>' if p.get('featured') else ''
    text = e(' '.join([p['title'], p['short'], *p['tags'], *p['cats']]).lower())
    SEARCH_FR[html.unescape(text)] = ' '.join(html.unescape(fr_text(e(x))) for x in [p['title'], p['short'], *p['tags'], *p['cats']]).lower() + ' ' + html.unescape(text)
    return f'''<article class="card {cls}" data-cat="{' '.join(p['cats'])}" data-text="{text}">
        {cover(p, r)}
        <div class="pbody">
          <div class="phead"><{lvl}><a href="{r}project/{p['slug']}.html">{e(p['title'])}</a></{lvl}>{feat}</div>
          <p class="clamp">{e(p['short'])}</p>
          {tags(p['tags'][:5])}
          <span class="see">{ph('arrow-square-out')} See more</span>
        </div>
      </article>'''

def award_photo(h): return next((f'assets/highlights/{x.name}' for x in (ROOT / 'assets/highlights').glob(h['slug'] + '.*') if x.suffix.lower() in PHOTO), None)

def highlight_card(h, r, wide=False, lvl='h2'):
    f = award_photo(h)
    pos = f' style="object-position:{h["pos"]}"' if h.get('pos') else ''
    pic = f'<span class="hpic"><img src="{r}{small(f)}" alt="{e(h.get("alt") or h["title"] + ", " + h["org"])}" loading="lazy"{pos}></span>' if f else f'<span class="hpic">{ph(h["icon"])}</span>'
    when = f'<p class="meta">{h["when"]}</p>' if h['when'] else ''
    return f'''<article class="card hcard{' wide' if wide else ''}" data-cat="{h['cat']}">
        {pic}
        <div class="pbody">
          <div class="phead"><{lvl}><a href="{r}award/{h['slug']}.html">{e(h['title'])}</a></{lvl}><span class="badge">{h['cat']}</span></div>
          <p class="horg">{e(h['org'])}</p>{when}
          <p>{e(h['text'])}</p>
          {tags(h['tags'])}
          <span class="see">{ph('arrow-right')} See details</span>
        </div>
      </article>'''

def filters(cats, label):
    return f'<div class="filters" role="group" aria-label="{label}">' + ''.join(f'<button data-filter="{c}" aria-pressed="{"true" if c == "All" else "false"}">{c}</button>' for c in ['All', *cats]) + '</div>'

NAV = [('index.html', 'Home'), ('research.html', 'Research'), ('projects.html', 'Projects'), ('highlights.html', 'Honors & Awards'), ('skills.html', 'Skills'), ('contact.html', 'Contact')]
SOCIAL = f'''<p class="social">
      <a href="{GH}" {ext} aria-label="GitHub">{ph('github-logo')}</a>
      <a href="{LINKEDIN}" {ext} aria-label="LinkedIn">{ph('linkedin-logo')}</a>
    </p>'''

def cta(r): return f'''
  <section class="wrap reveal">
    <div class="cta">
      <h2>Have a project in <span class="name">mind?</span></h2>
      <p>I am open to research collaborations, engineering roles and IEEE initiatives.</p>
      <a class="btn solid" href="{r}contact.html">Contact me</a>
    </div>
  </section>
'''

BUILT = []  # every page, for sitemap.xml

# ---------------------------------------------------------------- French version
# Every page is also written to /fr/ with its text looked up in fr.json (English -> French).
# The build stops if a text has no French version, so the two languages cannot drift apart.
FR = json.loads((ROOT / 'fr.json').read_text(encoding='utf8'))
FR_SVG = {'finds the waste': 'repère les déchets', 'plans the routes': 'planifie les trajets', 'route': 'trajet', 'Ground robot': 'Robot au sol', 'collects and sorts': 'ramasse et trie', 'Camera': 'Caméra', 'eyes, head': 'yeux, tête', 'Sensors': 'Capteurs', 'headrest, seat, wheel': 'appui-tête, siège, volant', 'Laptop': 'Ordinateur', 'detects and decides': 'détecte et décide', 'cabin node': 'nœud habitacle', 'gateway node': 'nœud passerelle', 'Phone': 'Téléphone', 'emergency centre': "centre d'urgence", 'Car': 'Voiture', 'simulated': 'simulée', 'CAN bus': 'bus CAN', 'encrypted message': 'message chiffré',
          'P: keeps swinging': 'P : oscille sans cesse', 'PD: settles': 'PD : stable', 'PV: settles': 'PV : stable', 'Position (target = 1)': 'Position (cible = 1)',
    'Simulated ball response': 'Réponse simulée de la balle', 'Time (s)': 'Temps (s)', 'Time to reach a new target position with each controller': 'Temps pour atteindre une nouvelle position cible avec chaque correcteur',
    'Ball position': 'Position balle', 'Camera': 'Caméra', 'Computes the tilt': "Calcule l'angle", 'Finds the ball': 'Trouve la balle', 'Servomotor': 'Servomoteur', 'Web page': 'Page web', 'Wired': 'Filaire', 'Wireless': 'Sans fil',
    'GSM module': 'Module GSM', 'Node 1': 'Nœud 1', 'Node 2': 'Nœud 2', 'Node 3': 'Nœud 3', 'cloud logging': 'données cloud', 'mobile network': 'réseau mobile',
    '2x16 LCD': 'LCD 2x16', 'Advice': 'Conseil', 'Sensor': 'Capteur', 'seq2seq, 900 KB': 'seq2seq, 900 Ko',
    '2 motor drivers': '2 cartes moteur', '3 fans': '3 ventilateurs', '3 potentiometers': '3 potentiomètres', '4 motors': '4 moteurs', 'Fan controller': 'Contrôleur', 'Phone': 'Téléphone',
    '11 per patient': '11 par patient', 'Classifier': 'Classifieur', 'Measurements': 'Mesures', 'Result': 'Résultat', 'risk flag': 'alerte de risque',
    'Central hub': 'Hub central', 'Dashboard': 'Interface', 'Room unit': 'Unité de salle'}
MISSING, SEARCH_FR = set(), {}

def fr_text(t):
    """French for one text, given and returned as HTML."""
    key = html.unescape(re.sub(r'\s+', ' ', t)).strip()
    if not re.search('[A-Za-z]{2}', key): return re.sub(r'(\d)\.(\d)', r'\1,\2', t).replace('%', '\u00a0%')
    if key in FR: out = FR[key]
    elif key.endswith(f' | {NAME}') and key.removesuffix(f' | {NAME}') in FR: out = FR[key.removesuffix(f' | {NAME}')] + f' | {NAME}'
    elif key.startswith('Show: ') and key[6:] in FR: out = 'Afficher : ' + FR[key[6:]]
    else: MISSING.add(key); return t
    out = re.sub(' ([:;?!%»])', '\u00a0\\1', out).replace('« ', '«\u00a0')
    return t[:len(t) - len(t.lstrip())] + out.replace('&', '&amp;').replace('"', '&quot;') + t[len(t.rstrip()):]

def fr_page(h):
    def tag(m):
        x = m[0]
        x = re.sub(r'\b(alt|aria-label|placeholder)="([^"]+)"', lambda a: f'{a[1]}="{fr_text(a[2])}"', x)
        if re.match(r'<meta (name="description"|property="og:(title|description)")', x): x = re.sub(r'content="([^"]+)"', lambda a: f'content="{fr_text(a[1])}"', x)
        return re.sub(r'data-text="([^"]+)"', lambda a: f'data-text="{e(SEARCH_FR[html.unescape(a[1])])}"', x)
    parts = re.split(r'(<script.*?</script>|<(?!/?b>)[^>]*>)', h, flags=re.S)
    h = ''.join(p if p.startswith('<script') else tag([p]) if re.match('<(?!/?b>)', p) else fr_text(p) if p.strip() else p for p in parts)
    # one folder deeper: shared files move up a level, page links stay inside /fr/
    h = re.sub(r'((?:src|href|poster)="|url\()((?:\.\./)*)(assets/|styles\.css|script\.js)', r'\1../\2\3', h)
    h = re.sub(r'srcset="[^"]+"', lambda m: re.sub(r'((?:\.\./)*)assets/', r'../\1assets/', m[0]), h)
    h = h.replace('Hammou-CV.pdf', 'Hammou-CV-fr.pdf')
    return re.sub(r'assets/diagrams/(?=[\w-]+\.svg)', 'assets/diagrams/fr/', h)

def fr_diagrams():
    out = ROOT / 'assets/diagrams/fr'; out.mkdir(exist_ok=True)
    for f in (ROOT / 'assets/diagrams').glob('*.svg'):
        (out / f.name).write_text(re.sub(r'(<text[^>]*>)([^<]+)', lambda m: m[1] + FR_SVG.get(m[2], m[2]).replace(' :', '\u00a0:'), f.read_text(encoding='utf8')), encoding='utf8', newline='\n')

def page(path, title, desc, body, current=None, image='assets/share.jpg'):
    lost = path == '404.html'  # shown at any address, so its links start from the site root
    r = '/' if lost else '../' * path.count('/')
    tail = '' if path == 'index.html' else path
    url, url_fr = SITE + tail, f'{SITE}fr/{tail}'
    if not lost: BUILT.append((url, url_fr))
    find = '<meta name="robots" content="noindex">' if lost else f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n<link rel="alternate" hreflang="en" href="{url}">\n<link rel="alternate" hreflang="fr" href="{url_fr}">\n<link rel="alternate" hreflang="x-default" href="{url}">'
    if path == 'index.html': find += '\n<meta name="google-site-verification" content="ZSlltGaHGwXauxsbGpPt99OqYfb8ODzkB6JurV2cy-k">'  # Google Search Console: keep, or the site is no longer verified
    full = f'{title} | {NAME}' if title else f'{NAME} | Embedded Systems & Control'
    nav = '\n'.join(f'      <a href="{r}{f}"{" aria-current=page" if f == (current or path) else ""}>{e(n)}</a>' for f, n in NAV)
    ld = '' if title else '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Baha eddine Hammou","jobTitle":"Electrical Engineer and PhD Candidate","address":{"@type":"PostalAddress","addressLocality":"Tunis","addressCountry":"TN"},"alumniOf":"Higher National Engineering School of Tunis (ENSIT)","knowsLanguage":["en","fr","ar"],"knowsAbout":["Embedded systems","Robust control","Mobile robots","ROS 2"],"sameAs":["%s","%s"]}
</script>
''' % (GH, LINKEDIN)
    switch = f'      <a class="lang" href="{r}fr/{"index.html" if lost else path}" lang="fr" hreflang="fr" aria-label="FR, version française">FR</a>'
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0a1411">
<meta property="og:title" content="{e(full)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
{find}
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/plex-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}styles.css">
{ld}<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<canvas id="flow" aria-hidden="true"></canvas>

<header class="nav">
  <div class="wrap nav-in">
    <a class="logo" href="{r}index.html" aria-label="{NAME}, home">B<span>H</span></a>
    <button class="menu" aria-expanded="false" aria-controls="links" aria-label="Menu">{ph('list')}</button>
    <nav id="links" aria-label="Main">
{nav}
{switch}
    </nav>
  </div>
</header>

<main id="main">
{body}{cta(r) if path == 'index.html' else ''}</main>

<footer>
  <div class="wrap">
    <h2>Get in touch</h2>
    <p class="sub">Email is the best way to reach me.</p>
    <p class="reach">{ph('envelope-simple')}<a href="mailto:{EMAIL}">{EMAIL}</a><button data-copy="{EMAIL}" aria-label="Copy email address">{ph('copy')}</button></p>
    <p class="meta also">You can also find me here</p>
    {SOCIAL}
    <p class="copy">© 2026 {NAME}</p>
    <p id="status" class="sr" role="status"></p>
  </div>
</footer>
<a class="totop" href="#top">{ph('arrow-up')}<span>Back to top</span></a>
<script src="{r}script.js"></script>
</body>
</html>
'''
    versions = [(path, doc)]
    if not lost:
        back = f'      <a class="lang" href="../{r}{path}" lang="en" hreflang="en" aria-label="EN, English version">EN</a>'
        a, b = doc.split(switch)
        a = a.replace('<html lang="en">', '<html lang="fr">').replace(f'canonical" href="{url}"', f'canonical" href="{url_fr}"').replace(f'og:url" content="{url}"', f'og:url" content="{url_fr}"')
        versions.append(('fr/' + path, fr_page(a) + back + fr_page(b)))
    for p, text in versions:
        assert not re.search('[\u2013\u2014]', text), f'long dash in {p}'
        out = ROOT / p
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding='utf8', newline='\n')

def title(t, s): return f'''  <section class="wrap title-block">
    <h1 class="title">{t}</h1>
    <p class="tagline">{s}</p>
  </section>
'''

# ==================================================================== pages
for p in PROJECTS: p['media_all'] = media(p)

# Home
every = [s for g in SKILLS.values() for s in g]
def row(items, cls):
    one = ''.join(f'<div>{icon(i)}{e(n)}</div>' for i, n in items)
    return f'<div class="track {cls}">{one}<div class="dup">{one}</div></div>'

def job(j):
    more = ''.join(f'<li>{x}</li>' for x in j['points'][1:])
    links = (f'<a class="see" href="project/{j["project"]}.html">{ph("arrow-square-out")} See the project</a>' if j.get('project') else '') + (f'<a class="see" href="{j["link"][1]}" {ext}>{ph("arrow-square-out")} {j["link"][0]}</a>' if j.get('link') else '')
    return f'''
      <li class="job reveal">
        <img src="assets/logos/{j['logo']}" alt="">
        <div>
          <div class="job-top"><h3>{j['title']}</h3><time>{j['when']}</time></div>
          <p class="meta">{j['org']}, {j['place']}</p>
          <p class="first">{j['points'][0]}</p>
          {f'<details><summary><span class="more">Show more</span><span class="less">Show less</span></summary><ul class="dots">{more}</ul>{tags(j["tags"])}</details>' if more else ''}
          {links}
        </div>
      </li>'''

# Home shows four projects as large panels that stack while scrolling
def panel(i, p):
    if p.get('clip'): pic = cover(p, '')
    else:
        s, alt = p['media_all'][0]
        pic = f'<span class="shot"><img src="{s}" alt="{e(alt)}" width="1600" height="900" loading="lazy"></span>'
    n, t = p['figures'][0]
    return f'''<article class="panel" style="--i:{i}"><div class="card panel-in">
        {pic}
        <div class="ptext">
          <h3 class="phead"><a href="project/{p['slug']}.html">{e(p['title'])}</a></h3>
          <p>{e(p['short'])}</p>
          <p class="fact"><strong>{e(n)}</strong><span>{e(t)}</span></p>
          <span class="see">See the project {ph('arrow-right')}</span>
        </div>
      </div></article>'''

def duo(h, lvl='h3'):
    pos = f' style="object-position:{h["pos"]}"' if h.get('pos') else ''
    return f'''<article class="prize" data-cat="{h['cat']}">
        <img src="{small(award_photo(h))}" alt="{e(h.get('alt') or h['title'] + ', ' + h['org'])}" loading="lazy"{pos}>
        <{lvl} class="phead"><a href="award/{h['slug']}.html">{e(h['title'])}</a></{lvl}>
        <p class="horg">{e(h['org'])}</p>
        <p class="meta">{h['when']}</p>
      </article>'''

# Newest first: when, page, title, one sentence, picture shown beside the list
LATEST = [
 ('Now', 'research.html', 'PhD: journal article submitted', 'It covers the control part of my thesis. I have also run new tests with the robot in wind.', 'assets/research/robot-track.jpg'),
 ('December 2026', 'award/tsyp14.html', '3rd place for CabinGuard at TSYP 14', 'A system that stops the car safely when the driver faints or has a seizure.', 'assets/highlights/tsyp14.jpg'),
 ('November 2026', 'award/unesco-ambassador.html', 'Silver medal from the UNESCO Chair EDE', 'As an ambassador for sustainable cities, announced at ICSRC 2026 in Tunis.', 'assets/highlights/unesco-ambassador.jpg'),
 ('October 2026', 'research.html#talks', 'Conference talk at CESS 2026', 'My paper on safe robot navigation in medical environments.', 'assets/research/cess-2026.jpg'),
]
page('index.html', '', 'Portfolio of Baha eddine Hammou, electrical engineer and PhD candidate in robust control of mobile robots, based in Tunis.', f'''  <section class="wrap hero">
    <div class="hero-text">
      <h1><span class="hi">Hello, I'm</span> <span class="name">{NAME}</span></h1>
      <p class="lead">Electrical engineer and PhD candidate. I build embedded systems and keep mobile robots on track when conditions get rough.</p>
      <p class="place">{ph('map-pin')} Bardo, Tunis, Tunisia</p>
      <p class="place">{ph('graduation-cap')} ENIT and Université Bourgogne Europe</p>
      <div class="actions">
        <a class="btn solid" href="assets/Baha-eddine-Hammou-CV.pdf" {ext}>View my CV</a>
        <a class="btn" href="projects.html">View my work</a>
        {SOCIAL.replace('<p ', '<span ').replace('</p>', '</span>')}
      </div>
    </div>
    <img class="portrait" src="assets/portrait.webp" width="840" height="840" alt="Portrait of {NAME} in a navy suit" fetchpriority="high">
  </section>

  <section class="wrap" aria-label="Key figures">
    <ul class="stats">
      <li><strong>{len(PROJECTS)}</strong><span>engineering projects built</span></li>
      <li><strong>{sum(h['slug'] not in ('wie-r8', 'sight') for h in HIGHLIGHTS)}</strong><span>awards, prizes and finals</span></li>
      <li><strong>14+</strong><span>IEEE partnerships closed</span></li>
      <li><strong>200+</strong><span>students reached in STEM outreach</span></li>
    </ul>
  </section>

  <section class="wrap">
    <div class="head reveal"><h2>Projects</h2><a class="see" href="projects.html">View all projects {ph('arrow-right')}</a></div>
    <div class="stack">
      {(chr(10) + '      ').join(panel(i, BY[k]) for i, k in enumerate(('hydrofirma', 'cabinguard', 'ball-balancing-table', 'edge-ai-stm32')))}
    </div>
  </section>

  <section class="wrap reveal" id="latest">
    <h2 class="left">Latest</h2>
    <div class="latest">
      <ol>{''.join(f'<li{" class=on" if i == 0 else ""}><p class="meta">{w}</p><h3><a href="{u}">{t}</a></h3><p>{x}</p></li>' for i, (w, u, t, x, f) in enumerate(LATEST))}</ol>
      <div class="peek" aria-hidden="true">{''.join(f'<img src="{f}" alt=""{" class=on" if i == 0 else ""} loading="lazy">' for i, (w, u, t, x, f) in enumerate(LATEST))}</div>
    </div>
  </section>

  <section class="wrap reveal" id="research">
    <div class="research">
      <figure class="sim">
        <canvas id="sim" role="img" aria-label="Animation of a robot following a figure-eight path while being pushed sideways"></canvas>
        <p class="hint"><span class="mouse">Move your cursor near the robot to blow it off course.</span><span class="touch">Tap near the robot to blow it off course.</span></p>
        <div class="sim-bar">
          <button class="btn small" id="comp" aria-pressed="true">Compensation: on</button>
          <output id="err">Error 0.0 cm</output>
        </div>
        <label class="push" for="push">Sideways push <input type="range" id="push" min="0" max="2" step="0.1" value="1"></label>
        <figcaption>Try it: switch compensation off, then push harder and watch the robot leave the path. This is a simplified browser simulation with a basic disturbance observer, not the thesis controller or its data.</figcaption>
      </figure>
      <div>
        <h2>Research</h2>
        <p class="intro">Keeping a mobile robot on its path when the real world pushes back.</p>
        <h3>Joint PhD in Electrical Engineering</h3>
        <p class="meta">Robust control of mobile robots, 2025 - 2028 (expected)<br>National Engineering School of Tunis (ENIT) and Université Bourgogne Europe, Tunis and Dijon</p>
        <ul class="dots">
          <li>Designed a flatness-based NFTSMC controller with swappable disturbance compensation: nonlinear observer, adaptive RBF or deep neural network.</li>
          <li>Tuned it by PSO in MATLAB/Simulink and ran it under ROS 2.</li>
          <li>Validated it on a real TurtleBot3. The DNN layer cut median tracking error by 88% and kept the robot on track in 8 of 12 runs.</li>
        </ul>
        <p><a class="see" href="research.html">{ph('arrow-right')} See my PhD research</a></p>
        <h3 class="gap">Earlier studies</h3>
        <p><b>Electrical Engineering Degree</b>, Electronics and Embedded Systems<br><span class="meta">ENSIT, Tunis, 2022 - 2025, GPA 3.5</span></p>
        <p><b>Preparatory Cycle for Engineering Schools</b>, Physics and Technology<br><span class="meta">IPEI El Manar, 2020 - 2022</span></p>
      </div>
    </div>
  </section>

  <section class="wrap work">
    <div class="work-head reveal">
      <h2>Experience</h2>
      <p class="intro">Three engineering internships across IoT, telecom and machine learning.</p>
    </div>
    <ol class="jobs">{''.join(map(job, JOBS))}
    </ol>
  </section>

  <section class="wrap reveal">
    <div class="head"><h2>Skills</h2><a class="see" href="skills.html">View all skills {ph('arrow-right')}</a></div>
    <div class="marquee" aria-hidden="true">{row(every[:11], '')}{row(every[11:], 'back')}</div>
  </section>

  <section class="wrap reveal">
    <div class="head"><h2>Honors and Awards</h2><a class="see" href="highlights.html">View all honors and awards {ph('arrow-right')}</a></div>
    <div class="duo">
      {(chr(10) + '      ').join(map(duo, HIGHLIGHTS[:2]))}
    </div>
  </section>
''')

# PhD research
nums = lambda xs: '<ul class="nums">' + ''.join(f'<li><strong>{e(n)}</strong><span>{e(t)}</span></li>' for n, t in xs) + '</ul>'
fig = lambda f, alt, cap, w, h, x='': f'<figure class="fig{x}"><img src="assets/research/{f}" alt="{e(alt)}" width="{w}" height="{h}" {'fetchpriority="high"' if f == 'robot-track.jpg' else 'loading="lazy"'}><figcaption>{cap}</figcaption></figure>'
page('research.html', 'PhD Research', f'PhD research of {NAME} on robust control and safe navigation of mobile robots, at ENIT and Université Bourgogne Europe.', title('My PhD Research', 'Mobile robots that hold their path when something pushes them, and stay out of places they must not enter.') + f'''
  <section class="wrap" aria-label="About the thesis">
    {fig('robot-track.jpg', 'A small two-wheeled TurtleBot3 robot at the centre of a figure-eight track taped on the floor, with a leaf blower aimed at it', 'The TurtleBot3 on its figure-eight track during a wind test. The leaf blower pushes it off course.', 1600, 762)}
    <div class="detail-in gap-top">
      <div>
        <h2>The question</h2>
        <div class="about">
          <p>A robot that follows its path perfectly in simulation can drift in the real world. Wheels slip, floors are uneven and loads change. In a hospital there is a second difficulty: <b>some areas are closed by a rule, not by a wall</b>, and staff can close a new one while the robot is moving.</p>
          <p>My thesis works on both problems with the same robot, a TurtleBot3 Burger. The long-term goal is a robot that can move safely and use little energy in places such as hospitals.</p>
        </div>
      </div>
      <aside class="card glance" aria-label="Key facts">
        <p><span class="meta">Degree</span><br><b>Joint PhD in Electrical Engineering, 2025 - 2028 (expected)</b></p>
        <p><span class="meta">Universities</span><br><b>ENIT, Tunis (LARA laboratory)</b><br><b>Université Bourgogne Europe, Dijon (ImViA laboratory)</b></p>
        <p><span class="meta">Supervisors</span><br><b>Imen Saidi and Toufik Bakir</b></p>
      </aside>
    </div>
  </section>

  <section class="wrap reveal">
    <div class="research-row">
      <div>
        <h2>Holding the path</h2>
        <div class="about">
          <p>The robot has one main controller that never changes. On top of it, I plug in different ways to cancel disturbances: an observer that estimates the push, a network that learns while driving, or a <b>deep neural network trained beforehand</b>. Because only that part changes, I can see what each one really brings.</p>
          <p>I tested them in MATLAB, then in a robot simulator, then on the real robot.</p>
        </div>
        {nums([('88%', 'lower median tracking error with the deep neural network'), ('8 of 12', 'real runs where the robot stayed on track')])}
        <p><a class="see" href="index.html#research">{ph('arrow-right')} Try the robot simulation</a></p>
      </div>
      {fig('robot-wind.jpg', 'A leaf blower on an orange block, aimed along a taped line at the TurtleBot3 robot', 'A newer wind test, separate from the results shown here.', 1200, 675)}
    </div>
    <figure class="fig gap-top"><span class="shot"><video class="clip" muted loop playsinline preload="none" poster="assets/video/wind-test-loop.jpg" width="1440" height="676" aria-label="Silent clip of a wind test: a person aims a leaf blower at the TurtleBot3 while it drives a small loop on the lab floor"><source src="assets/video/wind-test-loop.mp4" type="video/mp4"></video></span><figcaption>Another newer wind test: the robot drives a small loop while a leaf blower is aimed at it. It is also separate from the results above.</figcaption></figure>
  </section>

  <section class="wrap reveal">
    <div class="research-row flip">
      {fig('zone-replan.png', 'Map with purple avoid zones. The robot starts bottom left, a new zone appears on its route, and the red replanned path goes around it to the goal at top right', 'A new zone (7) appears on the route. The robot replans and goes around it (red) instead of driving through (blue).', 915, 631)}
      <div>
        <h2>Staying out of closed areas</h2>
        <div class="about">
          <p>I adapted A*, a classic path-finding method, so that the robot <b>keeps its distance from areas it must not enter</b>. An operator can add an area with one command, and the robot finds a new route from where it is.</p>
          <p>The method was tested on 100 random maps and on a simulated TurtleBot3. The next step is the real robot.</p>
        </div>
        {nums([('100 of 100', 'random maps where it found a safe path. The standard method crossed a closed area on 79.'), ('75 of 75', 'simulated robot trials that reached the goal without entering a closed area')])}
      </div>
    </div>
  </section>

  <section class="wrap reveal" id="talks">
    <h2>Publications and talks</h2>
    <article class="card talk">
      <img src="assets/research/cess-2026.jpg" alt="Baha eddine Hammou presenting the paper at CESS 2026, next to a screen showing its title" width="990" height="740" loading="lazy">
      <div class="pbody">
        <h3>Adaptive A* Navigation Planning for Safe TurtleBot3 Operation Amid Obstacles in Medical Environments</h3>
        <p class="horg">Conference paper and talk, CESS 2026</p>
        <p class="meta">October 28 - 30, 2026, Hammamet, Tunisia</p>
        <p>Baha eddine Hammou, Imen Saidi, Amine Abadi and Toufik Bakir. International Conference on Control, Energy, and Smart Systems.</p>
        <a class="see" href="https://www.researchgate.net/publication/417304208_Adaptive_A_Navigation_Planning_for_Safe_TurtleBot3_Operation_Amid_Obstacles_in_Medical_Environments" {ext}>{ph('arrow-square-out')} See it on ResearchGate</a>
      </div>
    </article>
    <p class="sub under-talk">A journal article on the control part of the thesis has been submitted.</p>
  </section>
''', image='assets/research/robot-track.jpg')

# Projects
cats = ['Embedded', 'IoT', 'AI', 'Software']
page('projects.html', 'Projects', f'Embedded systems, IoT, robotics and AI projects by {NAME}.', title('My Projects', 'Embedded systems, connected devices and edge AI, from competition prototypes to field deployments.') + f'''
  <section class="wrap filterable" aria-label="Project list">
    <label class="search"><span class="sr">Search projects</span>{ph('magnifying-glass')}<input type="search" placeholder="Search by name or technology" autocomplete="off"></label>
    <div class="bar"><h2 class="count">All projects (<span>{len(PROJECTS)}</span>)</h2>{filters(cats, 'Filter projects')}</div>
    <div class="grid2">
      {chr(10).join('      ' + project_card(p, '') for p in PROJECTS).strip()}
    </div>
    <p class="none" hidden>No project matches. Try another word or choose All.</p>
  </section>
''')

# Projects told as a full story replace the gallery and the short text
shot = lambda f, alt, cap, w, h, x='': f'<figure class="fig{x}"><img src="../{f}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
fixes = lambda xs: '<div class="fixes">' + ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in xs) + '</div>'
result = lambda slug, level, title, text: f'<a href="../award/{slug}.html"><span class="meta">{level}</span><strong>{e(title)}</strong><span>{text}</span></a>'
STORY = {'hydrofirma': lambda btns: dict(
  hero=('assets/projects/hydrofirma/1.jpg', 1600, 900),
  first=('The problem', ['Farming takes up to <b>80% of the water used in Tunisia</b>. Hydroponics, growing plants in water instead of soil, can use much less, but only if acidity and nutrients stay at the right level all day.',
         'The local systems I looked at managed one farm at a time and needed Wi-Fi close by. For my <b>end-of-studies project at Orange Digital Center</b>, I set out to build one that manages several farms and needs no internet.']),
  rest=f'''
  <section class="wrap reveal">
    <div class="research-row">
      <div>
        <h2>How it works</h2>
        <div class="about">
          <p>Each growing room has its own unit. It measures acidity, nutrients, water level, temperature, CO2 and light, then switches the pumps by itself.</p>
          <p>The units report by <b>long-range LoRa radio</b> to a Raspberry Pi hub, which saves the data and shows it on a dashboard. The farmer can change the targets or run the pumps by hand from there.</p>
        </div>
      </div>
      {shot('assets/diagrams/hydrofirma.svg', 'System diagram of Hydrofirma', 'Room units talk to the hub by radio, so the farm needs no internet.', 1200, 750)}
    </div>
  </section>

  <section class="wrap reveal">
    <h2>From drawing to working unit</h2>
    <div class="pair">
      {shot('assets/story/hydrofirma-case-3d.jpg', '3D model of the room unit case, with two round openings for the pumps', 'I designed the case in 3D.', 837, 606)}
      {shot('assets/story/hydrofirma-unit.jpg', 'Finished room unit on a desk: a white 3D-printed case with two pumps, clear tubes, probe cables and electronics under a clear lid', 'Then I printed it, wired it and connected the pumps and probes.', 1500, 844)}
    </div>
  </section>

  <section class="wrap reveal">
    <h2>The hard parts, and how I solved them</h2>
    {fixes([('Wi-Fi could not link distant farms', 'I switched to LoRa radio. It travels much further but carries very little data, so I <b>shortened every message</b> to a few letters and numbers.'),
            ('The probes gave unstable readings', 'Acidity and nutrient readings change with water temperature. At 15 °C, the nutrient reading needs a correction of about 23%. The unit now measures the water temperature, <b>corrects the reading</b>, and guides the user through calibration step by step.'),
            ('One slow task could block everything', 'The controller runs one task at a time, so waiting for a pump could stop the measurements. I split the program into <b>small scheduled tasks</b> that take turns.')])}
  </section>

  <section class="wrap reveal">
    <h2>See it working</h2>
    <figure class="fig gap-top"><video class="demo" controls preload="none" playsinline poster="../assets/video/hydrofirma-demo.jpg" width="1280" height="720" aria-label="Demo of the Hydrofirma prototype: probe calibration, live dashboard and switching to manual mode"><source src="../assets/video/hydrofirma-demo.mp4" type="video/mp4"></video><figcaption>Probe calibration, live values on the dashboard, then switching to manual mode. 94 seconds, no sound.</figcaption></figure>
  </section>

  <section class="wrap reveal">
    <div class="research-row flip">
      {shot('assets/story/hydrofirma-pitch.jpg', "Baha eddine Hammou speaking on stage with a headset microphone at Orange's Challenge PFE", "Presenting the project at Orange's Challenge PFE 2025.", 1305, 707)}
      <div>
        <h2>From student project to competitions</h2>
        <div class="about">
          <p>The prototype worked from sensor to dashboard and won <b>3rd place nationally</b> at Orange's Challenge PFE 2025. I then took Hydrofirma further with a team of seven, which I lead.</p>
          <p>We have since entered <b>three more competitions, national and international</b>. For them, we added an optional camera that checks leaves for early signs of disease.</p>
        </div>
        <div class="actions">{btns}</div>
      </div>
    </div>
  </section>

  <section class="wrap reveal">
    <h2>National and international results</h2>
    <div class="results">
      <a class="card top" href="../award/syp-hackathon.html"><span class="hpic"><img src="../assets/highlights/syp-hackathon.jpg" alt="Baha eddine Hammou holding the third place certificate on stage with two other people" width="1280" height="854" loading="lazy"></span>
        <span class="rbody"><span class="meta">International, 2026</span><strong>3rd Place, IEEE R8 SYP Hackathon</strong><span>The humanitarian technologies hackathon of IEEE Region 8, which covers Europe, the Middle East and Africa.</span></span></a>
      <div class="rlist">
        {result('orange-pfe', 'National, 2025', "3rd Place, Orange's Challenge PFE", 'For end-of-studies projects by engineering students across Tunisia.')}
        {result('tsyp-p2e', 'National, 2025', '3rd Place, TSYP 13 P2E Challenge', 'For turning a prototype into a full product with a business case.')}
        {result('tn2056', 'National, 2025', 'Finalist, TN2056 Challenge', 'For students and engineers who build solutions to real problems.')}
      </div>
    </div>
  </section>
'''),
'cabinguard': lambda btns: dict(
  hero=('assets/projects/cabinguard/1.jpg', 1238, 684),
  first=('The problem', ['A driver who faints or has a seizure cannot brake, steer or call for help. The car has to notice, stop safely and <b>send for help by itself</b>.',
         'It also has to avoid two dangerous mistakes: stopping when the driver is fine, and obeying a <b>fake brake command</b> sent by an attacker. The CABINGUARD-ADI challenge asked teams to solve all of this.']),
  rest=f'''
  <section class="wrap reveal">
    <div class="research-row">
      <div>
        <h2>How it works</h2>
        <div class="about">
          <p>A camera follows the eyes and head. Sensors in the headrest, seat and wheel feel shaking, slumping and grip. Ten times a second, the laptop decides between <b>normal driving, fainting and seizure</b>.</p>
          <p>If it confirms an emergency, it sounds an alert the driver can cancel. With no response, it sends the stop command over the <b>CAN bus</b>, the network that links a car's electronics, and an encrypted message to the emergency centre.</p>
        </div>
      </div>
      {shot('assets/diagrams/cabinguard-system.svg', 'System diagram of CabinGuard-ADI', 'The gateway checks every command before it reaches the simulated car.', 1200, 750)}
    </div>
  </section>

  <section class="wrap reveal">
    <h2>The electronics</h2>
    <p class="sub">Two ESP32 boards talk over a real 500 kbit/s CAN bus. One reads the sensors, the other acts as the gateway.</p>
    <div class="gap-top">{shot('assets/story/cabinguard-bench.jpg', 'CabinGuard electronics on the bench: two breadboards with force sensors, a potentiometer and a motion sensor, wired to ESP32 boards', 'Force sensors, steering knob, motion sensor and CAN transceivers on the bench.', 1400, 520)}</div>
    <figure class="fig gap-top"><a href="../assets/story/cabinguard-wiring.webp" aria-label="Open the wiring diagram in full size"><img src="../assets/story/cabinguard-wiring.webp" alt="Wiring diagram: a motion sensor, two force sensors, a steering knob and two touch pads connect to the first ESP32, which is linked to a second ESP32 through two MCP2551 CAN transceivers" width="2400" height="1105" loading="lazy"></a><figcaption>The full wiring, with every pin and resistor. Select it to see it in full size.</figcaption></figure>
  </section>

  <section class="wrap reveal">
    <h2>The hard parts, and how I solved them</h2>
    {fixes([('One bad sensor could stop the car', 'A covered camera or a loose wire must not cause an emergency stop. I limited how much each sensor can count, so <b>two different sensors must agree for 2 seconds</b> to confirm a faint or a seizure.'),
            ('Any device on a CAN bus can send a brake command', 'CAN has no built-in way to check who sent a message. Each command now carries a <b>secret-key signature and a counter</b>, so the gateway rejects forged, altered and replayed messages.'),
            ('A 5 V chip on a 3.3 V board', 'The CAN transceivers answer at 5 V, which is too much for the ESP32 pins. Two resistors bring the signal down to 3.3 V. I also wrote small <b>test programs that find wiring faults</b> without a multimeter.'),
            ('One corrupted byte silenced the gateway', 'On the bench, a single damaged byte stopped the gateway from reading every message after it. It now <b>drops the damaged line and keeps reading</b>.')])}
  </section>

  <section class="wrap reveal">
    <h2>See it working</h2>
    <figure class="fig gap-top"><video class="demo" controls preload="none" playsinline poster="../assets/video/cabinguard.jpg" width="1920" height="1080" aria-label="Two-minute demo video: a forged brake command is rejected, then a simulated fainting episode ends in a safe stop and an emergency message"><source src="../assets/video/cabinguard.mp4" type="video/mp4"></video><figcaption>A fake brake command is rejected, then the driver faints and the car stops on the hard shoulder. The sensor signals in this run are simulated. Two minutes, no sound.</figcaption></figure>
  </section>

  <section class="wrap reveal">
    <div class="research-row">
      <div>
        <h2>What the tests showed, and what they did not</h2>
        <div class="about">
          <p>The 79 of 80 result comes from <b>public recordings</b> of heart and driving data, with the camera and seat signals modelled.</p>
          <p>On the bench, <b>one person acted out</b> each faint and seizure, with a simulated pulse. This shows that the whole chain works, not that it can diagnose real patients.</p>
          <p>The system raised no false detection in 27.7 minutes of normal driving on the bench. A backup check did stop the car 7 times, each time with the motion sensor offline and the wheel still. That check still needs tuning on a real steering wheel.</p>
          <p>A decision usually took 6.7 ms, but a few went past the 100 ms limit on a laptop that was also processing video. A car would need a dedicated computer. <b>It has not been tested in a vehicle.</b></p>
        </div>
      </div>
      <div class="nums">
        <div><strong>265/265</strong><span>attack messages rejected on the real CAN bus</span></div>
        <div><strong>5/6</strong><span>acted faints detected, about 5 seconds after they began</span></div>
        <div><strong>4/5</strong><span>acted seizures detected, in 14 to 26 seconds</span></div>
        <div><strong>53 s</strong><span>for the emergency message to get through when the centre was offline</span></div>
      </div>
    </div>
  </section>

  <section class="wrap reveal">
    <div class="research-row flip">
      {shot('assets/highlights/tsyp14.jpg', 'Four team members outdoors at night, holding the IEEE VTS certificate made out to ENSIT', 'The IEEE VTS ENSIT team at TSYP 14.', 1018, 725)}
      <div>
        <h2>3rd place at TSYP 14</h2>
        <div class="about">
          <p>I built and led the project for the <b>IEEE VTS ENSIT team</b>. We won 3rd place in the CABINGUARD-ADI challenge, organised by IEEE VTS and EMBS in Tunisia.</p>
          <p>You can run the dashboard in your browser, trigger a faint or an attack, and watch how the system responds. All the code and test results are public.</p>
        </div>
        <div class="actions">{btns}</div>
      </div>
    </div>
  </section>
''')}

# The other projects: where each picture goes (its place in media_all, counted from 0) and its caption
#   about / part: beside the text; pair: two side by side; video: full width; pos: which part of the opening picture to keep
PLAN = {
 'ball-balancing-table': dict(pos='50% 70%', about=(2, 'The camera finds the ball, then the STM32 tilts the table.'), part=(3, 'In simulation, P keeps swinging while PD and PV settle.'), video=(1, 'The simulation, the camera view, the table in action and the team. 2 minutes 24 seconds.')),
 'edge-ai-stm32': dict(about=(2, 'From the temperature reading to the advice on the screen.'), part=(1, 'The sensor and the LCD share the same I2C lines.')),
 'can-monitoring': dict(),
 'fan-robot': dict(about=(1, 'The wiring, with the wireless links to the phone and the robot.'), video=(2, 'Turning the potentiometers changes the fans, and the readings appear on the phone. 42 seconds.')),
 'lumilearn': dict(pos='50% 0%', about=(1, 'The solar panels on the school roof.'), part=(2, 'The inverter and protection boxes inside the school.'), pair=[(3, 'The games page.'), (4, '3D render of the prototype.')]),
 'waste-robots': dict(about=(4, 'The drone finds the waste and the robot collects it.'), part=(3, 'The poster shown at TSYP 12.'), pair=[(1, 'A webcam test of the detection software.'), (2, 'Routes planned for ten vehicles in simulation.')]),
 'cx-pulse': dict(pos='50% 100%', about=(1, 'The map view, with invented demo data.'), part=(2, 'The assistant cites its source. Invented demo data.')),
 'life-saver': dict(whole=True),
 'network-coverage': dict(),
}
def figure(m, cap):
    f, alt = m
    tall = ''
    try:
        from PIL import Image
        with Image.open(ROOT / f) as im: size, tall = f' width="{im.width}" height="{im.height}"', ' tall' * (im.height > im.width)
    except Exception: size = ' width="1200" height="750"'
    return f'<figure class="fig{tall}"><img src="../{f}" alt="{e(alt)}"{size} loading="lazy"><figcaption>{cap}</figcaption></figure>'
paras = lambda xs: f'<div class="about">{"".join(f"<p>{x}</p>" for x in xs)}</div>'
said = lambda xs: '<div class="said">' + ''.join(f'<div><h2>{t}</h2>{paras(x)}</div>' for t, x in xs) + '</div>'
section = lambda x: f'''
  <section class="wrap reveal">
    {x}
  </section>
'''

# Project details
for p in PROJECTS:
    ms = p['media_all']
    near = sorted((q for q in PROJECTS if q is not p), key=lambda q: -len(set(q['cats']) & set(p['cats'])) - (.5 if q.get('featured') else 0))[:2]
    btns = ''.join(f'<a class="btn{" solid" if i == 0 else ""}" href="{u}" {ext}>{t}</a>' for i, (t, u) in enumerate(p['links']))
    acts = f'<div class="actions">{btns}</div>' if btns else ''
    prizes = [h for h in HIGHLIGHTS if h.get('project') == p['slug']]
    won = '<div class="wins">' + ''.join(f'<a class="won" href="../award/{h["slug"]}.html">{ph("trophy")}<span>{e(h["title"])}, {e(h["org"])}</span></a>' for h in prizes) + '</div>' if prizes else ''
    st = STORY[p['slug']](btns) if p['slug'] in STORY else None
    f, alt = ms[0]
    if st: top = f'<div class="fig hero-shot"><img src="../{f}" alt="{e(alt)}" width="{st["hero"][1]}" height="{st["hero"][2]}" fetchpriority="high"></div>'
    else:
        pl = PLAN[p['slug']]; img = f'<img src="../{f.removeprefix("crop:")}" alt="{e(alt)}" width="1600" height="760" fetchpriority="high"' + (f' style="object-position:{pl["pos"]}"' if pl.get('pos') else '') + '>'
        top = f'<div class="fig hero-shot{" whole" if pl.get("whole") else ""}{" drawn" if f.endswith(".svg") else ""}">' + (f'<span class="shot crop">{img}</span>' if f.startswith('crop:') else img) + '</div>'
    role = f'<li class="role"><span>My role</span><b>{e(p["role"])}</b></li>' if p['role'] else ''
    if st: body = section(said([st['first']])) + st['rest']
    else:
        about, own = ('About the project', p['about']), [(t, p[k]) for k, t in (('did', 'What I did'), ('wrong', 'What went wrong')) if p.get(k)]
        if not pl.get('about'): body = section(said([about, *own]) + acts)
        else:
            i, cap = pl['about']
            body = section(f'<div class="research-row top-row"><div><h2>{about[0]}</h2>{paras(about[1])}{acts}</div>{figure(ms[i], cap)}</div>')
            if pl.get('part'):
                i, cap = pl['part']
                body += section(f'<div class="research-row flip">{figure(ms[i], cap)}<div class="parts">{"".join(f"<div><h2>{t}</h2>{paras(x)}</div>" for t, x in own)}</div></div>')
            else: body += section(said(own))
        if pl.get('pair'): body += section('<h2>More pictures</h2><div class="pair even">' + ''.join(figure(ms[i], cap) for i, cap in pl['pair']) + '</div>')
        if pl.get('video'):
            i, cap = pl['video']; v = ms[i][0].removeprefix('video:')
            body += section(f'<h2>See it working</h2><figure class="fig gap-top"><video class="demo" controls preload="none" playsinline poster="../{v.removesuffix(".mp4")}.jpg" width="1280" height="720" aria-label="{e(ms[i][1])}"><source src="../{v}" type="video/mp4"></video><figcaption>{cap}</figcaption></figure>')
        used = {0, *(pl[k][0] for k in ('about', 'part', 'video') if pl.get(k)), *(i for i, _ in pl.get('pair', []))}
        assert used == set(range(len(ms))), f'{p["slug"]}: a picture has no place in PLAN'
    page(f'project/{p["slug"]}.html', p['title'], p['short'], f'''  <article class="wrap detail">
    <p class="back"><a href="../projects.html">{ph('arrow-left')} All projects</a></p>
    <h1 class="title">{e(p['title'])}</h1>
    <p class="meta">{e(p['meta'])}</p>
    {top}
    <ul class="stats keys" aria-label="Key facts">{''.join(f'<li><strong>{e(n)}</strong><span>{e(t)}</span></li>' for n, t in p['figures'])}{role}</ul>
    {won}
    {tags(p['tags'])}
  </article>
{body}
  <section class="wrap reveal">
    <h2>Similar projects</h2>
    <p class="sub">You might also be interested in these.</p>
    <div class="grid2">
      {(chr(10) + '      ').join(project_card(q, '../', lvl='h3') for q in near)}
    </div>
  </section>
''', current='projects.html', image=next((s for s, _ in ms if s.endswith('.jpg')), 'assets/share.jpg'))

# Honors and awards: three large ones, then the rest by year
TOP = ['wie-award', 'syp-hackathon', 'orange-pfe']
def award_row(h):
    pos = f' style="object-position:{h["pos"]}"' if h.get('pos') else ''
    when = f'<span class="meta">{h["when"]}</span>' if ' - ' in h['when'] else ''
    return f'''<article class="arow" data-cat="{h['cat']}">
          <img src="{small(award_photo(h))}" alt="{e(h.get('alt') or h['title'] + ', ' + h['org'])}" loading="lazy"{pos}>
          <div>
            <h3 class="phead"><a href="award/{h['slug']}.html">{e(h['title'])}</a></h3>
            <p class="horg">{e(h['org'])}</p>{when}
            <p>{e(h['text'])}</p>
          </div>
        </article>'''
def award_year(y):
    hs = [h for h in HIGHLIGHTS if h['slug'] not in TOP and (h['when'][:4] or h['year']) == y]
    return f'''<section class="year group"><h2>{y}</h2><div class="arows">
        {(chr(10) + '        ').join(map(award_row, hs))}
      </div></section>'''
AW = {h['slug']: h for h in HIGHLIGHTS}
page('highlights.html', 'Honors and Awards', f'Honors, awards and IEEE leadership of {NAME}.', title('Honors and Awards', 'Competitions, awards and the volunteer work behind them.') + f'''
  <section class="wrap filterable" aria-label="Honors and awards list">
    <div class="bar mid">{filters(['Hackathon', 'Challenge', 'IEEE'], 'Filter honors and awards')}</div>
    <div class="duo best group">
      {duo(AW[TOP[0]], 'h2')}
      {duo(AW[TOP[1]], 'h2')}
    </div>
    <div class="group third">{highlight_card(AW[TOP[2]], '', wide=True)}</div>
    <div class="years">
      {(chr(10) + '      ').join(award_year(y) for y in sorted({h['when'][:4] or h['year'] for h in HIGHLIGHTS if h['slug'] not in TOP}, reverse=True))}
    </div>
  </section>
''')

# Award details
for n, h in enumerate(HIGHLIGHTS):
    f, proj = award_photo(h), BY.get(h.get('project'))
    pic = f'<img src="../{f}" alt="{e(h["alt"])}">' if f else ''
    for k in (2, 3):
        extra = f'assets/highlights/{h["slug"]}-{k}.jpg'
        if (ROOT / extra).exists(): pic += f'<img src="../{extra}" alt="{e(h[f"alt{k}"])}" loading="lazy">'
    facts = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in h['facts'])
    acts = (f'<a class="btn solid" href="../project/{proj["slug"]}.html">See the {e(proj["title"])} project</a>' if proj else '') + ''.join(f'<a class="see" href="{u}" {ext}>{ph("arrow-square-out")} {t}</a>' for t, u in h.get('links', []))
    more = [HIGHLIGHTS[(n + k) % len(HIGHLIGHTS)] for k in (1, 2)]
    page(f'award/{h["slug"]}.html', f'{h["title"]}, {h["org"]}', h['text'], f'''  <article class="wrap detail award">
    <p class="back"><a href="../highlights.html">{ph('arrow-left')} All honors and awards</a></p>
    <h1 class="title">{e(h['title'])}</h1>
    <p class="horg">{e(h['org'])}</p>{f'<p class="meta">{h["when"]}</p>' if h['when'] else ''}
    <div class="award-in">
      <div class="award-pic">{pic}</div>
      <div>
        <div class="about">{''.join(f'<p>{x}</p>' for x in h['about'])}</div>
        <dl class="facts">{facts}</dl>
        {tags(h['tags'])}
        {f'<div class="actions">{acts}</div>' if acts else ''}
      </div>
    </div>
  </article>

  <section class="wrap reveal">
    <h2>More honors and awards</h2>
    <div class="grid2 gap-top">
      {(chr(10) + '      ').join(highlight_card(q, '../', lvl='h3') for q in more)}
    </div>
  </section>
''', current='highlights.html', image=f or 'assets/share.jpg')

# Skills. USED: the projects that show each skill; only what their own pages say
USED = {
 'C': ['can-monitoring', 'fan-robot'], 'C++': ['hydrofirma'], 'Python': ['cabinguard', 'edge-ai-stm32', 'cx-pulse', 'network-coverage'],
 'MATLAB / Simulink': ['PhD', 'ball-balancing-table', 'cabinguard'], 'STM32 / CubeMX': ['ball-balancing-table', 'edge-ai-stm32', 'can-monitoring', 'fan-robot'],
 'ESP32': ['hydrofirma', 'cabinguard'], 'Raspberry Pi': ['hydrofirma', 'ball-balancing-table', 'lumilearn'], 'ROS 2': ['PhD'],
 'CAN': ['cabinguard', 'can-monitoring'], 'I2C': ['edge-ai-stm32'], 'UART': ['fan-robot'], 'LoRa': ['hydrofirma'], 'MQTT': ['hydrofirma'],
 'Bluetooth': ['fan-robot'], 'Wi-Fi': ['lumilearn', 'fan-robot'],
}
def used(x): return '<a href="research.html">PhD Research</a>' if x == 'PhD' else f'<a href="project/{x}.html">{e(BY[x]["title"])}</a>'
def skill_group(g, items):
    rows = ''.join(f'<li class="skill">{icon(i)}<div><h4>{e(n)}</h4><p>{"".join(map(used, USED[n]))}</p></div></li>' for i, n in items if n in USED)
    rest = ''.join(f'<li>{icon(i)}{e(n)}</li>' for i, n in items if n not in USED)
    return f'''
    <div class="sgroup reveal">
      <h3>{g}</h3>
      <div>
        <ul class="skills">{rows}</ul>
        {f'<ul class="others" aria-label="Other skills">{rest}</ul>' if rest else ''}
      </div>
    </div>'''
groups = ''.join(skill_group(g, items) for g, items in SKILLS.items())
page('skills.html', 'Skills', f'Programming languages, embedded tools, protocols and certificates of {NAME}.', title('Certificates', 'Formal credentials in AI, deep learning and English.') + f'''
  <section class="wrap" aria-label="Certificates">
    <ul class="certs">{''.join(f'<li class="card"><img src="assets/logos/{i}" alt=""><b>{e(t)}</b><span class="meta">{e(o)}</span></li>' for t, o, i in CERTS)}</ul>
  </section>

  <section class="wrap skillset">
    <h2>My Skills</h2>
    <p class="tagline">Under each skill, the projects where I used it.</p>{groups}
    <div class="sgroup reveal">
      <h3>Languages</h3>
      <ul class="tongues">{''.join(f'<li><strong>{n}</strong><span>{l}</span></li>' for n, l in LANGUAGES)}</ul>
    </div>
  </section>
''')

# Contact
tile = lambda u, i, l, x='': f'<a href="{u}" {x} aria-label="{l}">{ph(i)}</a>'
page('contact.html', 'Contact', f'Contact {NAME} about research, engineering roles or IEEE work.', title("Let's Connect", 'Have a question or an idea? Write to me with the form below.') + f'''
  <section class="wrap contact" aria-label="Contact form">
    <div class="ways">{tile('mailto:' + EMAIL, 'envelope-simple', 'Email')}{tile(LINKEDIN, 'linkedin-logo', 'LinkedIn', ext)}{tile(GH, 'github-logo', 'GitHub', ext)}</div>
    <form id="form" data-to="{EMAIL}">
      <label for="f-name">Full name</label>
      <input id="f-name" name="name" autocomplete="name" required>
      <label for="f-mail">Email</label>
      <input id="f-mail" name="email" type="email" autocomplete="email" required>
      <label for="f-sub">Subject</label>
      <select id="f-sub" name="subject"><option>Research collaboration</option><option>Engineering role</option><option>Project idea</option><option>IEEE or volunteering</option><option>Other</option></select>
      <label for="f-msg">Message</label>
      <textarea id="f-msg" name="message" rows="7" required></textarea>
      <div class="send"><button class="btn solid">Write email</button><button class="btn" type="button" id="copy-msg">Copy message</button></div>
      <p class="meta">"Write email" opens your email app. If nothing opens, copy the message and send it to {EMAIL}.</p>
    </form>
  </section>
''')

# Page not found
page('404.html', 'Page not found', 'This page does not exist.', title('Page not found', 'The address may have changed, or the link may be wrong.') + '''
  <section class="wrap">
    <div class="actions mid"><a class="btn solid" href="/index.html">Go to the home page</a><a class="btn" href="/projects.html">See my projects</a></div>
  </section>
''')

# Search engines
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc></url>\n' for pair in BUILT for u in pair) + '</urlset>\n', encoding='utf8', newline='\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n', encoding='utf8', newline='\n')

print(f'Built {len(NAV)} pages and {len(PROJECTS)} project pages and {len(HIGHLIGHTS)} award pages.')
fr_diagrams()
assert not MISSING, 'No French in fr.json for:\n' + '\n'.join(sorted(MISSING))
