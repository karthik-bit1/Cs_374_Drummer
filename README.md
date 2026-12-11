# Cs_374_Drummer

Overview 

Our program is named Drummer. This program is designed to assign various components of a drumkit to designated keys. The keys interpret and then translate a string of characters imputed by the user into a wav audio file. This file can then be saved and compiled by our save_performance() function, which returns the audio as output.wav. Ultimately, this program serves to act a s a digital drum kit that allows the user to play different instruments at the press of a button. 

Installation: 
Our current project installation can be done on Ubuntu and is as follows: 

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


