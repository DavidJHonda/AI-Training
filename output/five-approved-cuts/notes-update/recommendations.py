"""Editorial calls for the current review. Keys use the original video and note identifiers."""
from collections import Counter

# Each row is teaching point, pacing, visual direction. A dash marks a completed cut.
# R means recommended, O optional, K keep as is.
calls = {
    1:'KOO',  # What Is AI?
    2:'O-O',  # Why Learn AI?
    3:'ROO',  # AI is Different
    4:'OOO',  # What’s an LLM?
    5:'RRO',  # Does AI Think?
    6:'OOO',  # Does School Matter?
    7:'OOO',  # Learn with AI
    8:'ROO',  # Work With AI
    9:'ROO',  # Where AI Works Best
    10:'OKO', # Your Home Base
    11:'R-O', # Questions Matter
    12:'RRO', # Prompting Matters
    13:'RRO', # Context Matters
    14:'R-O', # Evaluation Matters
    15:'ROO', # Beyond the First Answer
    16:'OOO', # When You Need More
    17:'OOO', # Understand AI
    18:'OOR', # Probability & Prediction
    19:'ROO', # How AI Learns
    20:'ROO', # Tokens
    21:'RKO', # Embeddings
    22:'ROR', # Transformer
    23:'ROO', # Layers
    24:'ROO', # Vector Space
    25:'ORO', # How AI Answers
    26:'KOO', # Why Answers Vary
    27:'OOO', # Avoid Traps
    28:'ORR', # Hallucination
    29:'OOO', # Training Bias
    30:'ROR', # Document Trap
    31:'ROR', # Trust Trap
    32:'R-O', # Flattery Trap
    33:'ROO', # Support Trap
    34:'ROO', # Fake Trap
    35:'ROO', # Navigate the Future
    36:'ROO', # Loudest Voices
    37:'ROR', # Pace of Change
    38:'ROR', # Big Downside
    39:'OOO', # Big Upside
    40:'R-O', # Where Will AI Land?
    41:'RRO', # AI Agents
    42:'ROO', # Work Changes
    43:'RRO', # Where AI Lives
    44:'ROO', # Build Your Skills
    45:'RRO', # Critical Thinking
    46:'ROR', # Honesty & Privacy
    47:'ROR', # Where’s the Line?
    48:'RKO', # People Skills
    49:'OOO', # Creative Thinking
    50:'OOO', # Curiosity
    51:'ROO', # What’s Next?
    52:'ROO', # AI Brain Break
    53:'RRO', # The Hanoi Rat Story
}
levels={'R':'Recommended change','O':'Optional change','K':'Keep as is'}
# Put the action first where a compliment could be misread as the decision.
wording={
 (1,0):'The track animation already shows the choices, the ranking and the final selection. That sequence completes “Choose from what already exists.” No extra sentence needed. Keep the full definition at 0:27 and the quick, silent topic list.',
 (1,2):'The music example works. For a tighter connection to the opening, use the history project throughout. Show recommendation AI ranking existing history clips, then generative AI creating a new project outline.',
 (4,0):'For “Large” at 0:25, you could replace “a huge number” with “billions of internal settings” to match the voice. Leave the full model definition at 0:34 alone. It identifies the mathematical system, how it uses learned patterns and what it predicts.',
 (4,2):'If you want to draw more attention to what changed, highlight only the added word “banana” and the new prediction. Keep the side-by-side food comparison.',
 (7,0):'You could hold the completed quiz prompt for one more beat. Keep every line, especially the instruction to wait for the student’s answer. At the earlier choice, you could add “Use your sources to review. Ask a coach for hints when you’re stuck.”',
 (21,1):'Keep the apparently repeated Coke and Pepsi rows and the pause before Citrus. The identical six scores create a puzzle that only the seventh column solves.',
 (26,0):'The two complete lines about sampling and temperature already explain their different jobs. Keep “Others” grouped so students can see why 32% doesn’t make it the winning name.',
 (28,0):'If you keep the trend statistic instead of taking the recommended trim, name the study and put a readable source beside the bars. Keep “Only the tools and questions tested” and the later distinction between unverified and false.',
 (32,0):'Soften “will simply default” to “may agree too readily” at 2:41. The revised ending already works. Keep the contrast between approval and improvement.',
 (33,2):'You could show the contact information again during the final hold so students can find it easily. Keep the restrained dark screen and stable layout. No extra movement here.',
 (48,1):'Keep the question about giving Maya credit and the quiet beat for students to try their own words. The second visit to the project teaches a different skill from the first.',
}
def annotate(data):
    for film in data['films']:
        i=film['i'];row=calls[i]
        assert (row[1]=='-')==(i in data['cuts'])
        for n in film['notes']:
            j={'Teaching point':0,'Keep':1,'Try a trim':1,'Visual direction':2}[n[0]]
            if n[0]=='Keep':assert row[j]=='K'
            if (i,j) in wording:n[3]=wording[i,j]
            n.append(levels[row[j]])
    data['courseCalls']=[levels[k] for k in 'RROROO']
    data['sectionCalls']=[levels[k] for k in 'ORORORK']
    assert len(data['courseCalls'])==len(data['summary'])-1
    assert len(data['sectionCalls'])==len(data['sections'])
    for entry in data['first']:
        i=entry[0]
        # The trim is the primary recommendation. The citation is the alternative.
        if i==28:
            entry[1:]=[116,'Drop the unsourced trend statistic and show the original source check.']
        assert any(n[2]==entry[1] and n[4]==levels['R'] for n in data['films'][i-1]['notes'])
    print(Counter(n[4] for d in data['films'] for n in d['notes']))
