"""Builds the whole site. Edit the content below, then run:  python build.py

Photos are picked up automatically:
  assets/projects/<slug>/1.jpg, 2.jpg ...   shown first in that project's gallery
                                            (describe them in the project's alts=[...])
  assets/highlights/<slug>.jpg              replaces the icon on that highlight
                                            (describe it in the highlight's alt='...')
"""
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
# diagram: columns of boxes ("Title|subtitle"); links: labels between columns
PROJECTS = [
 dict(slug='hydrofirma', title='Hydrofirma', cats=['IoT', 'AI'], featured=True, meta='Orange Digital Center, 2025',
  short='A smart hydroponic farm: ESP32 units measure and control each room, and report to a Raspberry Pi hub over long-range LoRa radio.',
  tags=['ESP32', 'Raspberry Pi', 'LoRa', 'MQTT', 'Node-RED', 'C++', 'Computer vision'],
  alts=['Hydrofirma room unit prototype: a white 3D-printed case with two pumps on the front, a pH board, an ultrasonic sensor and wiring under a clear lid'],
  diagram=[['Room unit|ESP32', 'Room unit|ESP32'], ['Central hub|Raspberry Pi'], ['Dashboard|Node-RED']], links_txt=['LoRa', 'MQTT'],
  media=[('assets/figures/hydrofirma-logo.webp', 'Hydrofirma logo, a seedling growing in a drop of water')],
  about=['Hydrofirma began as my <b>end-of-studies project at Orange Digital Center</b>. Farms in dry, remote areas often have no reliable internet, so the design does not depend on it.',
         'ESP32 room units read and calibrate the sensors and run in manual or automatic mode, scheduled with TaskScheduler. They talk to a Raspberry Pi hub over <b>LoRa P2P</b>. The hub passes the data to a Node-RED dashboard over MQTT and logs it to CSV.',
         'I then founded the startup Hydrofirma and lead its team of seven. It placed <b>3rd at the IEEE R8 SYP Hackathon, Orange\'s Challenge PFE 2025 and the TSYP 13 P2E Challenge</b>. The competition version adds an optional camera module that checks leaves for early signs of disease.'],
  links=[('Visit website', 'https://hydrofirma-launchpad.vercel.app/'), ('Source code', GH + '/P2E-Challenge-TSYP-13')]),
 dict(slug='cabinguard', title='CabinGuard-ADI', cats=['AI', 'Embedded'], featured=True, meta='IEEE VTS TSYP14, 2026',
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
  links=[('Live demo', 'https://baha-eddine-hammou.github.io/Cabin_Guard_TSYP14/'), ('Source code', GH + '/Cabin_Guard_TSYP14')]),
 dict(slug='lumilearn', title='LumiLearn', cats=['IoT', 'Embedded'], featured=True, meta='Siliana, Tunisia',
  short='A solar-powered learning hub that serves lessons over local Wi-Fi to a rural school with no grid power or internet.',
  tags=['Raspberry Pi', 'Wi-Fi hotspot', 'Solar power', 'Offline first'],
  alts=['LumiLearn website home page, with a welcome message, a search box and links to audio books, stories, courses, quizzes and games',
        'Two solar panels on the school roof in Siliana, with a team member fixing the mount', 'Solar inverter and electrical protection boxes on a wall in the school',
        'LumiLearn games page with a math puzzle and a memory card game',
        '3D render of the LumiLearn prototype: a solar panel, a power unit and a small screen'],
  about=['LumiLearn brings digital lessons to <b>Sidi Moualla Primary School in rural Siliana, which has neither grid power nor internet</b>.',
         'A Raspberry Pi 5 stores the learning material and shares it through its own Wi-Fi hotspot, and the whole hub runs on solar power. During the installation, children and teachers tried its games, quizzes, books and audio lessons on tablets.',
         'I co-led the project with Moez Soltani, in a team of students from ENSIT and ENSI. It reached the <b>Top 3 at Tech4Good Tunisia-Lebanon</b>, and then secured the Tech4Good funding that turned the idea into a working installation.'],
  links=[('Visit website', 'https://ensit.ieee.tn/chapters/cs/cs-game/Lumilearn-version-finale-lumilearn/Lumilearn-version-finale-lumilearn/public/apropos_en.html')]),
 dict(slug='cx-pulse', title='CX Pulse', cats=['AI', 'Software'], featured=True, meta='Orange AI Hackathon, 2026',
  short='An app for telecom operators that shows which customers may leave, why they will call, and which network sites to fix first.',
  tags=['Python', 'XGBoost', 'LightGBM', 'CatBoost', 'FastAPI', 'scikit-learn', 'DuckDB', 'pandas', 'Leaflet', 'AWS'],
  alts=['CX Pulse title card with its map and customer screens, using invented demo data',
        'Map of Tunisia with network sites coloured by quality of experience, using invented demo data',
        'CX Pulse assistant ranking the sites to fix first and citing its source, using invented demo data'],
  about=['Telecom operators often see churn, support contacts and network quality in separate tools. CX Pulse brings them together. I built it with team ENSINOVA at the <b>Orange AI Hackathon 2026, among 45 teams</b>.',
         '<b>Churn prediction</b> uses gradient boosting on monthly customer history, where few customers leave. CatBoost reached a cross-validated PR-AUC of 0.48.',
         '<b>Next contact reason</b> is a classifier with more than 30 classes that blends XGBoost and LightGBM. Its weighted F1 was 0.372 in cross-validation and 0.370 on the public leaderboard, so the offline test could be trusted.',
         '<b>Quality of experience</b> is an open formula from 0 to 100, built from call and data-session measurements. Over successive versions its correlation with churn rose from 0.05 to 0.29, with weights calibrated on public leaderboard feedback.',
         'The web app has a map, a customer view, ranked actions and an assistant that <b>answers only from computed results and cites its source</b>. The main lesson: when a service fails can matter more than how often. The screens shown here use invented demo data.'], links=[]),
 dict(slug='can-monitoring', title='Vehicle Monitoring over CAN', cats=['Embedded', 'IoT'], meta='ENSIT, 2024',
  short='Three STM32 nodes share voltage and temperature readings over a CAN bus, then send them to the cloud over GSM.',
  tags=['STM32', 'CAN', 'GSM', 'ThingSpeak', 'Low power', 'Embedded C'],
  diagram=[['Node 1|STM32', 'Node 2|STM32', 'Node 3|STM32'], ['GSM module|mobile network'], ['ThingSpeak|cloud logging']], links_txt=['CAN', ''],
  about=['This system monitors a vehicle remotely, in real time. <b>Three STM32 nodes on a CAN bus</b> sample voltage and temperature and exchange the readings.',
         'The data goes to the ThingSpeak cloud through a GSM module, where it can be followed live and logged.',
         'When the vehicle is inactive, the real-time clock drives a low-power sleep mode. That <b>cut power consumption by over 30%</b>.'], links=[]),
 dict(slug='ball-balancing-table', title='Ball Balancing Table', cats=['Embedded', 'IoT'], meta='ENSIT, 2024',
  short='A table that tilts itself to keep a ball in place, using a camera, a Raspberry Pi, an STM32 and two servomotors.',
  tags=['MATLAB', 'Simulink', 'PID control', 'STM32', 'Raspberry Pi', 'OpenCV', 'ThingSpeak'],
  alts=['The finished ball balancing table: a blue ball on a white plate held by a centre pivot and two servomotors, with a camera and a Raspberry Pi mounted on an aluminium frame'],
  media=[('video:assets/video/ball-balancing-table.mp4', 'Project video, 2 minutes 24 seconds: the MATLAB simulation, the camera tracking the ball, the web page, the table in action and the team presenting its work'),
         ('assets/diagrams/ball-balancing-system.svg', 'System diagram: a camera above the table sends images to a Raspberry Pi 4 B, which finds the ball and sends its position to an STM32F4 that computes the tilt and drives the two servomotors. The Raspberry Pi also exchanges data with a web page through ThingSpeak'),
         ('assets/diagrams/ball-balancing-response.svg', 'Simulated ball position over three seconds: with a P controller the ball keeps swinging around the target, while with PD and PV controllers it settles in under a second')],
  about=['This was our <b>end-of-year project in the 2nd year of Electrical Engineering at ENSIT</b>. A camera watches the ball, and the table tilts to bring it back to where it should be.',
         'I did the <b>theoretical study and the MATLAB simulation</b>. I modelled the ball, the table and the servomotors, then compared P, PD, PV and PID controllers in Simulink before the build. In simulation, a P controller alone leaves the ball swinging around the target, while PD and PV bring it to rest.',
         'The plate rests on a centre pivot, and two servomotors tilt it. A camera above it films the ball, and a Raspberry Pi 4 B finds the ball in the image and sends its position to an <b>STM32F4</b>, which computes the tilt and drives the motors. We ran <b>all four controllers on the real table</b>. <b>ThingSpeak</b> links the table to a web page.',
         'I built it with Nizar Hamza (Raspberry Pi programming and mechanical design), Haifa Achir (image processing) and Tasnim Chourabi (web interface). It was supervised by Mr. Abdou Zaafouri and evaluated by Mr. Fethi Farhani.'],
  links=[('Source code', 'https://github.com/nizarhamza/ball_balancing_table'), ('LinkedIn post', 'https://www.linkedin.com/posts/baha-eddine-hammou_project-collaboration-webdevelopment-ugcPost-7203098306560851968-cLar/')]),
 dict(slug='edge-ai-stm32', title='Edge AI on STM32', cats=['AI', 'Embedded'], meta='STM32F407, 2025',
  short='Shrinking a language model until it fits on a microcontroller that reads the temperature and gives advice.',
  tags=['STM32', 'TensorFlow Lite', 'STM32Cube.AI', 'Python', 'Quantization', 'Distillation'],
  diagram=[['Sensor|DS1621'], ['STM32F407|seq2seq, 900 KB'], ['Advice|2x16 LCD']], links_txt=['', ''],
  about=['The goal was to run a language model <b>directly on an STM32F407 microcontroller</b>. It reads a temperature sensor and recommends heating, cooling or no change on a small LCD. The subject was proposed by Actia.',
         'I tried three routes. T5-small with knowledge distillation stayed too large. A quantized MobileBERT gave good results but still exceeded the memory. A <b>custom sequence-to-sequence model came down to about 900 KB</b>, small enough for the chip.',
         'The work showed how much memory, rather than accuracy, decides which model can be used at the edge.'],
  links=[('Source code', GH + '/Data-Management-Systems-with-STM32-and-LLM')]),
 dict(slug='life-saver', title='Life Saver Chatbot', cats=['Software'], meta='Hexabot plugin, 2024',
  short='A hackathon prototype of a chatbot that warns people about dangerous weather and guides them to help.',
  tags=['TypeScript', 'Hexabot', 'Weather API', 'Docker'],
  media=[('assets/figures/life-saver-workflow.webp', 'Life Saver conversation flow in the Hexabot visual editor')],
  about=['Life Saver is a chatbot for people caught in <b>extreme weather</b>. The conversation offers three paths: check for danger, find shelter and reach emergency contacts.',
         'I built it on the open-source Hexabot platform with a <b>custom TypeScript plugin</b> that reads temperature and wind from a live weather service and replies with a warning or an all-clear.',
         'It is a prototype, and its weather check currently uses one fixed test location. Built with Molka Weslati.'],
  links=[('Source code', GH + '/Life_Saver_Hexabot_Plugin')]),
 dict(slug='heart-screening', title='Heart Disease Screening', cats=['AI', 'Embedded'], meta='IEEE EMBS challenge, 2023',
  short='A machine learning model that flags likely heart disease, paired with the schematic of a device to take the measurements.',
  tags=['Python', 'XGBoost', 'scikit-learn', 'ESP32', 'PCB design'],
  diagram=[['Measurements|11 per patient'], ['Classifier|XGBoost'], ['Result|risk flag']], links_txt=['', ''],
  about=['Built for the IEEE EMBS challenge at TSYP, this project explores <b>early screening for chronic disease</b>, starting with the heart.',
         'An XGBoost classifier was trained on a public dataset of <b>918 patient records</b> with 11 measurements each, such as resting blood pressure, cholesterol and maximum heart rate.',
         'Alongside the model, the team drew the schematic of an ESP32 device to take readings and prototyped a dashboard and an app. It is a student prototype, not a medical device.'],
  links=[('Source code', GH + '/EMBS_Challengee')]),
 dict(slug='fan-robot', title='Fan Controller and Robot', cats=['Embedded', 'IoT'], meta='STM32F4, 2024',
  short='A fan controller passes its readings over Bluetooth to a four-motor robot, which relays them to the cloud.',
  tags=['Embedded C', 'STM32', 'PWM', 'Bluetooth', 'ESP8266', 'USART', 'EXTI', 'ThingSpeak'],
  alts=['The fan controller: three fans, two red motor driver boards and a breadboard with potentiometers'],
  media=[('assets/diagrams/fan-controller-wiring.svg', 'Wiring diagram: three potentiometers feed an STM32F4 that drives three fans through two motor drivers and sends readings over Bluetooth to a phone and to a robot, which uploads them to ThingSpeak over Wi-Fi'),
         ('video:assets/video/fan-controller.mp4', '42-second demo video: turning the potentiometers changes the fans, and the readings appear live on a phone over Bluetooth')],
  about=['My <b>first embedded systems project</b> grew into two STM32F4 systems that work as one connected setup.',
         'The first controls the speed of three fans from three potentiometers. I programmed the STM32F4 <b>at register level</b>, with PWM to set the fan speeds and external interrupts (EXTI). The potentiometer readings go to a phone through a Bluetooth module connected over USART.',
         'The second drives a four-motor robot. It receives the data from the fan hub and sends it to the <b>ThingSpeak cloud</b> through an ESP8266 Wi-Fi module.'], links=[('LinkedIn post', 'https://www.linkedin.com/posts/baha-eddine-hammou_thrilled-to-share-my-first-embedded-systems-ugcPost-7164369594462285824-u0et/')]),
 dict(slug='network-coverage', title='Mobile Network Coverage', cats=['Software'], meta='Get Wireless, 2024',
  short='Python scripts that turn field measurements into colour-coded coverage maps in QGIS.',
  tags=['Python', 'QGIS', 'pandas', 'Mapping'],
  media=[('crop:assets/figures/network-coverage-map.webp', 'Road map with measurement points coloured green for good signal and red for poor signal')],
  about=['During my internship at Get Wireless I <b>automated the analysis of mobile coverage quality</b>, using only open-source tools.',
         'One script converts the raw Excel measurements, a second builds the base map of Tunisia in QGIS, and a third places every measurement on it. Each point is coloured by comparing its signal level with a threshold.',
         'The result is a map and report that show <b>where coverage is good and where it is not</b>.'],
  links=[('Source code', GH + '/Automating-the-analysis-of-mobile-network-coverage-quality-with-Python-and-QGIS')]),
]

# ---------------------------------------------------------------- highlights
HIGHLIGHTS = [
 dict(slug='wie-award', pos='50% 32%', alt='Baha eddine Hammou holding the IEEE Region 8 WIE Student Affinity Group of the Year plaque', title='Affinity Group of the Year', org='IEEE WIE Student Branch award, Region 8', when='2024', cat='IEEE', icon='trophy',
  text='I led the WIE affinity group that won this award. Its STEM outreach reached 200+ young students in Tunisia.', tags=['Leadership', 'STEM outreach']),
 dict(slug='darrel-chong', alt='Participants and organisers of Humanovators 1.0 in a group photo', title='Bronze Award', org='IEEE Darrel Chong Student Activity Award', when='2026', cat='IEEE', icon='trophy',
  text='Won by the IEEE ENSIT Student Branch for Humanovators 1.0, a social entrepreneurship event with 100+ attendees. I was its Event Manager.', tags=['Event management', 'Social entrepreneurship']),
 dict(slug='syp-hackathon', alt='Baha eddine Hammou holding the third place certificate on stage with two other people', title='3rd Place', org='IEEE R8 SYP Hackathon', when='2026', cat='Hackathon', icon='medal',
  text='Awarded to Hydrofirma, our smart hydroponic farming startup.', tags=['IoT', 'LoRa', 'Agritech'], project='hydrofirma'),
 dict(slug='orange-pfe', alt='The end-of-studies prototype: a white 3D-printed farm unit with two pumps, sensors and wiring', title='3rd Place', org="Orange's Challenge PFE", when='2025', cat='Challenge', icon='medal',
  text='Awarded to Hydrofirma, which began as my end-of-studies project at Orange Digital Center.', tags=['ESP32', 'Raspberry Pi'], project='hydrofirma'),
 dict(slug='tsyp-p2e', alt='The Hydrofirma farm unit with its pumps and tubing connected, as shown in the P2E Challenge presentation', title='3rd Place', org='TSYP 13 P2E Challenge', when='', cat='Challenge', icon='medal',
  text='Hydrofirma again, this time presented as a full product with a business case.', tags=['Startup', 'Pitching'], project='hydrofirma'),
 dict(slug='tech4good', alt='Solar panels installed on a roof for LumiLearn', title='Top 3', org='Tech4Good Tunisia-Lebanon', when='', cat='Challenge', icon='sun',
  text='For LumiLearn, the solar-powered offline learning hub for a rural school in Siliana.', tags=['Solar', 'Education'], project='lumilearn'),
 dict(slug='sdc4', alt='Baha eddine Hammou on stage with nine other people in front of a screen reading 2nd Place', title='2nd Place', org='IEEE SIGHT Day Congress 4.0', when='2026', cat='Challenge', icon='medal',
  text='Won with the IEEE ENSIT SIGHT team in the Non-Technical Challenge.', tags=['Humanitarian tech', 'Teamwork']),
 dict(slug='wie-r8', alt='Baha eddine Hammou on stage giving a keynote on WIE Region 8 opportunities', title='WIE Region 8 Collaborations', org='Corresponding Member, IEEE WIE Region 8', when='', cat='IEEE', icon='handshake',
  text='I lead the collaboration team, which has closed 14+ partnerships, and represented the region in Grenoble, Kraków and Budapest.', tags=['Partnerships', 'Team lead']),
 dict(slug='sight', pos='50% 0%', alt='Baha eddine Hammou at the IEEE ENSIT SIGHT stand, beside large red SIGHT letters', title='Founder, IEEE ENSIT SIGHT', org='Higher National Engineering School of Tunis', when='', cat='IEEE', icon='hand-heart',
  text='I founded the SIGHT group at ENSIT, which brings engineering students to humanitarian projects.', tags=['Humanitarian tech', 'Volunteering']),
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
  points=['Designed a modular architecture of ESP32 room units linked to a Raspberry Pi hub over LoRa P2P.', 'Implemented sensor acquisition and calibration with TaskScheduler, in manual and automatic modes.', 'Built a Node-RED dashboard for real-time monitoring over MQTT, with CSV data logging.', 'Took it further as the startup Hydrofirma, which placed 3rd in three competitions and was a finalist at TN2056.'],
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
    url = f'https://cdn.jsdelivr.net/npm/simple-icons@13/icons/{n}.svg' if kind == 'si' else f'https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/{n}/{n}-plain.svg'
    return f'<i class="logo-i" style="--i:url({url})" aria-hidden="true"></i>'

def diagram(p):
    """Draws the project's system diagram as an SVG file."""
    cols, W, H, BW, BH = p['diagram'], 1200, 750, 300, 132
    gap = (W - 100 - BW * len(cols)) / (len(cols) - 1)
    pos = [[(50 + i * (BW + gap), H / 2 - BH / 2 + (j - (len(c) - 1) / 2) * 190) for j in range(len(c))] for i, c in enumerate(cols)]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui,sans-serif" text-anchor="middle"><defs><linearGradient id="g" x2="1" y2="1"><stop stop-color="#275242"/><stop offset="1" stop-color="#14281f"/></linearGradient><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#f2b452"/></marker></defs><rect width="{W}" height="{H}" fill="url(#g)"/>']
    for i in range(len(cols) - 1):
        for x, y in pos[i]:
            for x2, y2 in pos[i + 1]:
                o.append(f'<path d="M{x+BW:.0f} {y+BH/2:.0f}L{x2-6:.0f} {y2+BH/2:.0f}" stroke="#f2b452" stroke-width="4" marker-end="url(#a)"/>')
        if p['links_txt'][i]:
            mid = pos[i][0][0] + BW + gap / 2
            top = min(pos[i][0][1], pos[i + 1][0][1]) if len(cols[i]) > 1 else pos[i][0][1] + (24 if len(p['links_txt'][i]) < 7 else -28)  # long labels go above the boxes
            o.append(f'<text x="{mid:.0f}" y="{top + 10:.0f}" font-size="28" font-weight="600" fill="#f6cf92">{e(p["links_txt"][i])}</text>')
    for c, ps in zip(cols, pos):
        for t, (x, y) in zip(c, ps):
            a, b = t.split('|')
            o.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{BW}" height="{BH}" rx="18" fill="#0f1f19" stroke="#a9cdbb" stroke-opacity=".45" stroke-width="2"/><text x="{x+BW/2:.0f}" y="{y+60:.0f}" font-size="34" font-weight="700" fill="#f4f6f1">{e(a)}</text><text x="{x+BW/2:.0f}" y="{y+100:.0f}" font-size="25" fill="#b7c6be">{e(b)}</text>')
    f = ROOT / f'assets/diagrams/{p["slug"]}.svg'
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(''.join(o) + '</svg>', encoding='utf8')
    return f'assets/diagrams/{p["slug"]}.svg', f'System diagram of {p["title"]}'

def media(p):
    d = ROOT / 'assets/projects' / p['slug']
    own = [(f'assets/projects/{p["slug"]}/{f.name}', dict(enumerate(p.get('alts', []), 1)).get(i, f'{p["title"]}, photo {i}')) for i, f in enumerate(sorted(x for x in d.glob('*') if x.suffix.lower() in PHOTO), 1)] if d.exists() else []
    return own + ([diagram(p)] if p.get('diagram') else []) + p.get('media', [])

src = lambda s, r: s if s.startswith('http') else r + s

def picture(m, r, lazy=True):
    s, alt = m
    crop = s.startswith('crop:')
    return f'<span class="shot{" crop" if crop else ""}"><img src="{src(s.removeprefix("crop:"), r)}" alt="{e(alt)}" width="1200" height="750"{" loading=lazy" if lazy else ""}></span>'

def project_card(p, r, cls='pcard', lvl='h2'):
    feat = '<span class="badge">Featured</span>' if p.get('featured') else ''
    text = e(' '.join([p['title'], p['short'], *p['tags'], *p['cats']]).lower())
    return f'''<article class="card {cls}" data-cat="{' '.join(p['cats'])}" data-text="{text}">
        {picture(p['media_all'][0], r)}
        <div class="pbody">
          <div class="phead"><{lvl}><a href="{r}project/{p['slug']}.html">{e(p['title'])}</a></{lvl}>{feat}</div>
          <p class="clamp">{e(p['short'])}</p>
          {tags(p['tags'][:5])}
          <span class="see">{ph('arrow-square-out')} See more</span>
        </div>
      </article>'''

def highlight_card(h, r, wide=False, lvl='h2'):
    f = next((x for x in (ROOT / 'assets/highlights').glob(h['slug'] + '.*') if x.suffix.lower() in PHOTO), None)
    pos = f' style="object-position:{h["pos"]}"' if h.get('pos') else ''
    pic = f'<span class="hpic"><img src="{r}assets/highlights/{f.name}" alt="{e(h.get("alt") or h["title"] + ", " + h["org"])}" loading="lazy"{pos}></span>' if f else f'<span class="hpic">{ph(h["icon"])}</span>'
    more = f'<a class="see" href="{r}project/{h["project"]}.html">{ph("arrow-square-out")} See {e(BY[h["project"]]["title"])}</a>' if h.get('project') else ''
    when = f'<p class="meta">{h["when"]}</p>' if h['when'] else ''
    return f'''<article class="card hcard{' wide' if wide else ''}" data-cat="{h['cat']}">
        {pic}
        <div class="pbody">
          <div class="phead"><{lvl}>{e(h['title'])}</{lvl}><span class="badge">{h['cat']}</span></div>
          <p class="horg">{e(h['org'])}</p>{when}
          <p>{e(h['text'])}</p>
          {tags(h['tags'])}
          {more}
        </div>
      </article>'''

def filters(cats, label):
    return f'<div class="filters" role="group" aria-label="{label}">' + ''.join(f'<button data-filter="{c}" aria-pressed="{"true" if c == "All" else "false"}">{c}</button>' for c in ['All', *cats]) + '</div>'

NAV = [('index.html', 'Home'), ('projects.html', 'Projects'), ('highlights.html', 'Highlights'), ('skills.html', 'Skills'), ('contact.html', 'Contact')]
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

def page(path, title, desc, body, current=None, call=True, image='assets/share.jpg'):
    lost = path == '404.html'  # shown at any address, so its links start from the site root
    r = '/' if lost else '../' * path.count('/')
    url = SITE + ('' if path == 'index.html' else path)
    if not lost: BUILT.append(url)
    find = '<meta name="robots" content="noindex">' if lost else f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">'
    full = f'{title} | {NAME}' if title else f'{NAME} | Embedded Systems & Control'
    nav = '\n'.join(f'      <a href="{r}{f}"{" aria-current=page" if f == (current or path) else ""}>{n}</a>' for f, n in NAV)
    ld = '' if title else '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Person","name":"Baha eddine Hammou","jobTitle":"Electrical Engineer and PhD Candidate","address":{"@type":"PostalAddress","addressLocality":"Tunis","addressCountry":"TN"},"alumniOf":"Higher National Engineering School of Tunis (ENSIT)","knowsLanguage":["en","fr","ar"],"knowsAbout":["Embedded systems","Robust control","Mobile robots","ROS 2"],"sameAs":["%s","%s"]}
</script>
''' % (GH, LINKEDIN)
    html = f'''<!DOCTYPE html>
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
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,700&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@phosphor-icons/web@2.1.1/src/regular/style.css">
<link rel="stylesheet" href="{r}styles.css">
{ld}<script>document.documentElement.classList.add('js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<canvas id="flow" aria-hidden="true"></canvas>

<header class="nav" id="top">
  <div class="wrap nav-in">
    <a class="logo" href="{r}index.html" aria-label="{NAME}, home">B<span>H</span></a>
    <button class="menu" aria-expanded="false" aria-controls="links" aria-label="Menu">{ph('list')}</button>
    <nav id="links" aria-label="Main">
{nav}
    </nav>
  </div>
</header>

<main id="main">
{body}{cta(r) if call else ''}</main>

<footer>
  <div class="wrap">
    <h2>Get in touch</h2>
    <p class="sub">Email is the best way to reach me.</p>
    <p class="reach">{ph('envelope-simple')}<a href="mailto:{EMAIL}">{EMAIL}</a><button data-copy="{EMAIL}" aria-label="Copy email address">{ph('copy')}</button></p>
    <p class="reach">{ph('phone')}<a href="tel:+21654076508">+216 54 076 508</a><button data-copy="+21654076508" aria-label="Copy phone number">{ph('copy')}</button></p>
    <p class="meta also">You can also find me here</p>
    {SOCIAL}
    <p class="copy">© 2026 {NAME}</p>
    <p id="status" class="sr" role="status"></p>
  </div>
</footer>
<a class="totop" href="#top" aria-label="Back to top">{ph('arrow-up')}</a>
<script src="{r}script.js"></script>
</body>
</html>
'''
    assert not re.search('[\u2013\u2014]', html), f'long dash in {path}'
    out = ROOT / path
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding='utf8', newline='\n')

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

jobs = ''.join(f'''
    <article class="card job reveal">
      <div class="org"><img src="assets/logos/{j['logo']}" alt="">{j['org']}<span>{j['place']}</span></div>
      <div>
        <div class="job-top"><h3>{j['title']}</h3><time>{j['when']}</time></div>
        <p class="meta">{j['role']}</p>
        <ul class="dots">{''.join(f'<li>{x}</li>' for x in j['points'])}</ul>
        {tags(j['tags'])}
        {f'<a class="see" href="project/{j["project"]}.html">{ph("arrow-square-out")} See the project</a>' if j.get('project') else ''}
        {f'<a class="see" href="{j["link"][1]}" {ext}>{ph("arrow-square-out")} {j["link"][0]}</a>' if j.get('link') else ''}
      </div>
    </article>''' for j in JOBS)

slides = '\n      '.join(project_card(p, '', 'slide', 'h3') for p in PROJECTS if p.get('featured'))
nfeat = sum(1 for p in PROJECTS if p.get('featured'))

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
      <li><strong>{sum(h['slug'] not in ('wie-r8', 'sight') for h in HIGHLIGHTS)}</strong><span>awards and top 3 places</span></li>
      <li><strong>14+</strong><span>IEEE partnerships closed</span></li>
      <li><strong>200+</strong><span>students reached in STEM outreach</span></li>
    </ul>
  </section>

  <section class="wrap reveal">
    <h2>Skills</h2>
    <p class="sub">The languages, boards, tools and protocols I work with.</p>
    <div class="marquee" aria-hidden="true">{row(every[:11], '')}{row(every[11:], 'back')}</div>
    <p class="all"><a href="skills.html">View all skills {ph('arrow-right')}</a></p>
  </section>

  <section class="wrap narrow">
    <h2 class="reveal">Experience</h2>
    <p class="sub reveal">Three engineering internships across IoT, telecom and machine learning.</p>{jobs}
  </section>

  <section class="wrap reveal" id="research">
    <h2>Research</h2>
    <p class="sub">Keeping a mobile robot on its path when the real world pushes back.</p>
    <div class="research">
      <div>
        <h3>Joint PhD in Electrical Engineering</h3>
        <p class="meta">Robust control of mobile robots, 2025 - 2028 (expected)<br>National Engineering School of Tunis (ENIT) and Université Bourgogne Europe, Tunis and Dijon</p>
        <ul class="dots">
          <li>Designed a flatness-based NFTSMC controller with swappable disturbance compensation: nonlinear observer, adaptive RBF or deep neural network.</li>
          <li>Tuned it by PSO in MATLAB/Simulink and ran it under ROS 2.</li>
          <li>Validated it on a real TurtleBot3. The DNN layer cut median tracking error by 88% and kept the robot on track in 8 of 12 runs.</li>
        </ul>
        <h3 class="gap">Earlier studies</h3>
        <p><b>Electrical Engineering Degree</b>, Electronics and Embedded Systems<br><span class="meta">ENSIT, Tunis, 2022 - 2025, GPA 3.5</span></p>
        <p><b>Preparatory Cycle for Engineering Schools</b>, Physics and Technology<br><span class="meta">IPEI El Manar, 2020 - 2022</span></p>
      </div>
      <figure class="sim">
        <canvas id="sim" role="img" aria-label="Animation of a robot following a figure-eight path while being pushed sideways"></canvas>
        <div class="sim-bar">
          <button class="btn small" id="comp" aria-pressed="true">Compensation: on</button>
          <output id="err">Error 0.0 cm</output>
        </div>
        <label class="push" for="push">Sideways push <input type="range" id="push" min="0" max="2" step="0.1" value="1"></label>
        <figcaption>Try it: switch compensation off, then push harder and watch the robot leave the path. This is a simplified browser simulation with a basic disturbance observer, not the thesis controller or its data.</figcaption>
      </figure>
    </div>
  </section>

  <section class="wrap reveal">
    <h2>Highlights</h2>
    <p class="sub">Awards and volunteer leadership with IEEE since 2022.</p>
    <div class="grid2">
      {highlight_card(HIGHLIGHTS[0], '', lvl='h3')}
      {highlight_card(next(h for h in HIGHLIGHTS if h['slug'] == 'tech4good'), '', lvl='h3')}
    </div>
    <p class="all"><a href="highlights.html">View all highlights {ph('arrow-right')}</a></p>
  </section>

  <section class="wrap reveal" aria-roledescription="carousel" aria-label="Featured projects">
    <h2>Projects</h2>
    <p class="sub">A selection of what I have designed and built.</p>
    <div class="carousel">
      <button class="arrow" data-go="-1" aria-label="Previous project">{ph('caret-left')}</button>
      <div class="slides" tabindex="0">
      {slides}
      </div>
      <button class="arrow" data-go="1" aria-label="Next project">{ph('caret-right')}</button>
    </div>
    <div class="under"><div class="bars">{''.join(f'<button aria-label="Show project {i+1}"{" aria-current=true" if i == 0 else ""}></button>' for i in range(nfeat))}</div>
    <a href="projects.html">View all projects {ph('arrow-right')}</a></div>
  </section>
''')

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

# Project details
for p in PROJECTS:
    ms = p['media_all']
    def stage(i, m):
        s, alt = m
        hide = ' hidden' if i else ''
        if s.startswith('video:'):
            return f'<video class="view" controls preload="none" playsinline poster="{src(s[6:].removesuffix('.mp4') + '.jpg', "../")}" aria-label="{e(alt)}"{hide}><source src="{src(s[6:], "../")}" type="video/mp4"></video>'
        crop = ' crop' if s.startswith('crop:') else ''
        return f'<span class="view{crop}"{hide}><img src="{src(s.removeprefix("crop:"), "../")}" alt="{e(alt)}"{" loading=lazy" if i else ""}></span>'
    def thumb(i, m):
        s, alt = m
        inner = f'<img src="{src(s[6:].removesuffix('.mp4') + '.jpg', "../")}" alt=""><span class="play">{ph("play")}</span>' if s.startswith('video:') else f'<img src="{src(s.removeprefix("crop:"), "../")}" alt="">'
        return f'<button data-view="{i}" aria-label="Show: {e(alt)}"{" aria-current=true" if i == 0 else ""}>{inner}</button>'
    thumbs = f'<div class="thumbs">{"".join(thumb(i, m) for i, m in enumerate(ms))}</div>' if len(ms) > 1 else ''
    near = sorted((q for q in PROJECTS if q is not p), key=lambda q: -len(set(q['cats']) & set(p['cats'])) - (.5 if q.get('featured') else 0))[:2]
    btns = ''.join(f'<a class="btn{" solid" if i == 0 else ""}" href="{u}" {ext}>{t}</a>' for i, (t, u) in enumerate(p['links']))
    page(f'project/{p["slug"]}.html', p['title'], p['short'], f'''  <article class="wrap detail">
    <p class="back"><a href="../projects.html">{ph('arrow-left')} All projects</a></p>
    <h1 class="title">{e(p['title'])}</h1>
    <p class="meta">{e(p['meta'])}</p>
    <div class="gallery{'' if thumbs else ' single'}">
      <div class="stage">{''.join(stage(i, m) for i, m in enumerate(ms))}</div>
      {thumbs}
    </div>
    {tags(p['tags'])}
    <h2>About the project</h2>
    <div class="about">{''.join(f'<p>{x}</p>' for x in p['about'])}</div>
    {f'<div class="actions">{btns}</div>' if btns else ''}
  </article>

  <section class="wrap reveal">
    <h2>Similar projects</h2>
    <p class="sub">You might also be interested in these.</p>
    <div class="grid2">
      {(chr(10) + '      ').join(project_card(q, '../', lvl='h3') for q in near)}
    </div>
  </section>
''', current='projects.html', image=next((s for s, _ in ms if s.endswith('.jpg')), 'assets/share.jpg'))

# Highlights
page('highlights.html', 'Highlights', f'Awards and IEEE leadership of {NAME}.', title('Highlights and Awards', 'Competitions, awards and the volunteer work behind them.') + f'''
  <section class="wrap filterable" aria-label="Highlight list">
    <div class="bar mid">{filters(['Hackathon', 'Challenge', 'IEEE'], 'Filter highlights')}</div>
    <div class="grid2">
      {(chr(10) + '      ').join(highlight_card(h, '', wide=i == 0) for i, h in enumerate(HIGHLIGHTS))}
    </div>
  </section>
''')

# Skills
groups = ''.join(f'''
    <h3>{g}</h3>
    <ul class="tiles">{''.join(f'<li>{icon(i)}<span>{e(n)}</span></li>' for i, n in items)}</ul>''' for g, items in SKILLS.items())
page('skills.html', 'Skills', f'Programming languages, embedded tools, protocols and certificates of {NAME}.', title('My Skills', 'From bare-metal firmware to robot control.') + f'''
  <section class="wrap skillset" aria-label="Skill list">{groups}
    <h3>Languages</h3>
    <ul class="tiles">{''.join(f'<li><strong>{n}</strong><span>{l}</span></li>' for n, l in LANGUAGES)}</ul>
  </section>

  <section class="wrap">
    <h2>Certificates</h2>
    <p class="sub">Formal credentials in AI, deep learning and English.</p>
    <ul class="certs">{''.join(f'<li class="card"><img src="assets/logos/{i}" alt=""><b>{e(t)}</b><span class="meta">{e(o)}</span></li>' for t, o, i in CERTS)}</ul>
  </section>
''')

# Contact
tile = lambda u, i, l, x='': f'<a href="{u}" {x} aria-label="{l}">{ph(i)}</a>'
page('contact.html', 'Contact', f'Contact {NAME} about research, engineering roles or IEEE work.', title("Let's Connect", 'Have a question or an idea? Write to me with the form below.') + f'''
  <section class="wrap contact" aria-label="Contact form">
    <div class="ways">{tile('mailto:' + EMAIL, 'envelope-simple', 'Email')}{tile(LINKEDIN, 'linkedin-logo', 'LinkedIn', ext)}{tile(GH, 'github-logo', 'GitHub', ext)}{tile('tel:+21654076508', 'phone', 'Phone')}</div>
    <form id="form" data-to="{EMAIL}">
      <label for="f-name">Full name</label>
      <input id="f-name" name="name" autocomplete="name" required>
      <label for="f-mail">Email</label>
      <input id="f-mail" name="email" type="email" autocomplete="email" required>
      <label for="f-sub">Subject</label>
      <select id="f-sub" name="subject"><option>Research collaboration</option><option>Engineering role</option><option>Project idea</option><option>IEEE or volunteering</option><option>Other</option></select>
      <label for="f-msg">Message</label>
      <textarea id="f-msg" name="message" rows="7" required></textarea>
      <button class="btn solid">Write email</button>
      <p class="meta">This opens your email app with the message ready to send.</p>
    </form>
  </section>
''', call=False)

# Page not found
page('404.html', 'Page not found', 'This page does not exist.', title('Page not found', 'The address may have changed, or the link may be wrong.') + '''
  <section class="wrap">
    <div class="actions mid"><a class="btn solid" href="/index.html">Go to the home page</a><a class="btn" href="/projects.html">See my projects</a></div>
  </section>
''', call=False)

# Search engines
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{u}</loc></url>\n' for u in BUILT) + '</urlset>\n', encoding='utf8', newline='\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n', encoding='utf8', newline='\n')

print(f'Built {len(NAV)} pages and {len(PROJECTS)} project pages.')
