samples={35:[10.7,13,18,27,36,47,59,76,94,112,129,135]}
edits={35:[(0,10.6)]}
split={}
samples[38]=[4,20,39,56,70,82,117,130,143,151,166,174,187,204,212,226,239,251]
split[38]=[(110.16,'Take a look'),(247.09,'more powerful AI,')]
samples[37]=[12,27,34,43,57,72,98,107,116,125,149,160,173,188,197,202,215]
samples[39]=[3,17,23,27,32,51,75,82,94,104,116,119,133,143,148,167,185,193]
samples[41]=[5,9,15,22,26,31,37,45,54,64,79,95,107,124,137,144,152,158,168,179]
samples[36]=[5,18,32,44,66,78,94,101,107,120,126,135,145,152,162,172]
samples[40]=[5,21,45,52,55,70,86,98,104,117,124,141,155,169,185,212,227]
samples[42]=[4,32,49,55,68,74,78,95,104,111,132,144,163,172,188,193,209,224,235,250]
samples[43]=[3,14,28,43,55,65,71,82,90,101,112,129,143,159,171,182,199,208,218,233,242]
narr='Prompts/Navigate-the-Future-Narration.mp4'
def take(a,b,t1,t2,*caps,path=narr,gain=1.0):
 return (a,b,path,t1,t2,gain,list(caps))
edits[38]=[take(110.16,116.5,53.04,55.08,(53.34,54.93,"Think about a voice cloning scam.")),(244.46,247.09)]
edits[37]=[take(32.96,36.64,27.43,36.49,(27.84,30.83,'If you try a prompt today, you might get an incredibly'),(30.83,33.23,'realistic image of a dog with four legs'),(33.23,36.16,'and a sign that actually correctly spells the word PARK.'))]
edits[39]=[take(19.98,23.18,81.64,86.15,(81.8,83.44,'read a restaurant menu aloud,'),(83.44,85.94,'and analyze data to prepare for a flood.')),(172.63,182.37)]
split[39]=[(19.98,'and help someone')]
edits[36]=[take(26.33,28.79,0,1.93,(0,1.74,'Here’s Dario Amodei.')),take(67.07,71.87,17.77,22.79,(17.87,20.31,'Hinton actually left his position at Google specifically'),(20.31,22.57,'to speak openly about the risks of AI.')),(154.91,157.53),(161.5,166.13)]
split[36]=[(26.33,'On the left is'),(67.22,', and recently')]
edits[40]=[take(99.66,120.4,86.27,99.22,(86.56,88.52,'Think about early text services.'),(88.77,90.44,'They let phone companies send'),(90.44,92.31,'short utility updates to their customers.'),(92.98,95.21,'It was young people who took that basic tool'),(95.21,98.74,'and helped turn texting into an everyday, continuous conversation.')),(174.25,181.24),take(218.98,229.90,218.73,224.87,(218.98,222.05,'Some of the biggest results are the ones nobody predicted.'),(222.5,224.44,'That’s the best reason to stay curious.'),path='Prompts/where-will-ai-land-4.mp4')]
split[40]=[(181.24,'We routinely fail')]
edits[41]=[(110.78,124.89),take(135.62,173.95,108.13,127.26,(108.46,110.42,'First, you tell it what you want.'),(110.46,112.76,'Second, it breaks the job into steps.'),(112.84,114.61,'Third, it uses a tool.'),(114.75,116.33,'Fourth, it checks the result.'),(116.51,118.81,'For instance, if it’s coding an app for you'),(118.81,120.9,'and a button still doesn’t fit on your phone screen,'),(121,124.12,'the agent can loop back, try again, or ask you for help.'),(124.46,126.94,'You are the one who ultimately decides if the change works.'))]
split[41]=[(135.62,'Step 1 is the goal.'),(173.95,'Agents do the work,')]
edits[42]=[take(27.06,35.5,145.45,150.12,(145.73,147.57,'The best approach right now is to start with'),(147.57,149.85,'the tasks that AI already handles well.')),take(35.5,40.16,153.397,155.32,(153.4,155.24,'What sets you apart is what you know.')),(81.18,91.61),take(248.69,252.10,143.18,145.44,(143.46,145.17,'Now it’s on you to learn.'))]
split[42]=[(91.61,'That brings us to')]
edits[43]=[take(84.64,84.8,175.26,176.81,(175.59,176.78,'Let’s use a rough example.')),(140.54,150.29),take(158.65,168.27,201.84,204.83,(201.95,204.68,'And what does that data center mean for the people who live nearby?')),take(237.65,245.55,204.88,207.63,(205.09,207.48,'For someone else, that’s part of their neighborhood.'))]
split[43]=[(158.65,'A facility of this size')]
