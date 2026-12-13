Overview 

Our program is named Drummer. This program is designed to assign various components of a drum kit to designated keys. Each key is connected to a different instrument and allows the user to play the specific sound when pressed. The keys work to interpret and then translate a string of characters inputted by the user into a .wav audio file. This file can then be saved and compiled by our save_performance() function, which returns the audio as output.wav. Ultimately, this program serves to act as a digital drum kit that allows the user to play different instruments at the press of a button. 

Installation: 
Our current project installation can be done in ubuntu and is as follows: 

(replace with your path)
cd /mnt/c/Users/OneDrive/Desktop/PPL/Final/

rm -rf ~/myenv
python3 -m venv ~/myenv
~/myenv/bin/pip install numpy
~/myenv/bin/pip install sounddevice
sudo apt update
sudo apt install libportaudio2

(replace with your file)
~/myenv/bin/python your_script.py


Example:
The music can be compiled as the user inputs a string of characters. This specific example allows the user to play each instrument within the digital drum kit: 

B -> Z -> X -> A -> S -> D -> C -> V -> G 

this would play the bass, kick, snare, high tom, mid tom, low tom, closed hat, open hat, and the cowbell all in order. 

This is defined within the program’s grammar: 
Bass      : B -> "bass.wav"
Kick      : Z -> "kick.wav"
Snare     : X -> "snare.wav"
HighTom   : A -> "tom_high.wav"
MidTom    : S -> "tom_mid.wav"
LowTom    : D -> "tom_low.wav"
ClosedHat : C -> "hat_closed.wav" choke=hihat
OpenHat   : V -> "hat_open.wav" choke=hihat
Cowbell   : G -> "cowbell.wav"

Each letter plays the corresponding sound until the user enters Q, which terminates the program and saves the recording as output.wav


Main Features:
Our program is unique because it contains several key features that work together to create a fascinating way to create and record musical performances:

-The first of which is built around 9 main instruments. These nine instruments help build a custom drum kit containing only the specific sounds we would like to produce. 

-Each instrument is assigned to individual keys, allowing for the user to play these instruments and easily create music by a simple and easily repeatable press of a key.

-The sounds themselves were also built to be replicable and consistent, allowing for different sounds to be mixed more easily. This is done by using NumPy to mathematically build the instrument sounds, allowing for consistent results. Although this also does limit the live adjustment of sound duration and pitch, it ensures each sound will be relatively relatable to the others by using previously set parameters. 

-A really important part of our program was incorporating audio playback. This allows the user to run the program and play different sounds to build their own musical performance that is then recorded and stored until the user plays the saved file. This feature takes our program beyond being a mere soundboard and lets the user build real songs and combine these instruments to build musical projects. 

-Another distinct feature can be seen in the addition of choke audio. Within this, we can see instruments such as the open and closed hi-hats that interrupt each other when being overlapped, allowing for a unique construction of different possible blends.


Keyboard Controls: 
Similar to the previous grammar definitions, this serves as a clear map of controls and keys that can be used to create audio. 

KEY         INSTRUMENT/FEATURE

B     ->    BASS

Z     ->    KICK

X     ->    SNARE

A     ->    HIGH TOM

S     ->    MID TOM

D     ->    LOW TOM

C     ->    CLOSED HAT

V     ->    OPEN HAT

G     ->    COWBELL

Q     ->    SAVE AND QUIT   

Users can ultimately press any key to play that specific sound or save and quit their recording using "Q" producing an output.wav file for playback. 



Overall Design Structure:

The program primarily works by reading the instrument definitions and their assigned keys, and then the lexer works on different tokens within the configuration using regular expressions. After checking each token, the keys are then correctly connected to each instrument. Afterwards, NumPy creates the individual sounds to then be played. After the sounds have been made, the audio can then be saved in output.wav to then be played, demonstrating the completely built song. 
