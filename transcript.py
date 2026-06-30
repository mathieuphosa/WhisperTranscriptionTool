"""
Script Name: transcript.py
Description: This script allows transcription of mp3 files using OpenAI's whisper model. You can perform batch transcription.

Authors: Gaspard Pepin, Mathieu Phosanarack
Version: 1.0
"""

import os

def prGreen(s): print("\033[92m {}\033[00m".format(s))
def prYellow(s): print("\033[93m {}\033[00m".format(s))

prYellow("Importing ...")
try:
	import whisper
	prGreen("Import successfull !")
except ImportError as e:
	print(f"Error : {e}")

#MODELS

input_model = input("Which modele ?\n1: base\n2: medium\n3: large\n>")

if input_model == "1":
	output_model = "base"
	model = whisper.load_model("base", device="cuda")
elif input_model == "2":
	output_model = "medium"
	model = whisper.load_model("medium", device="cuda")
elif input_model == "3":
	output_model = "large"
	model = whisper.load_model("large", device="cuda")
else:
	print("Quitting ...")
	exit()

#FICHIERS

print("\n")

input_choice = input("Demo, test or loop ?\n1: demo.mp3\n2: test on file\n3: loop in current folder\n>")

if input_choice == "1":
	result = model.transcribe("demo.mp3")
	prGreen("Writing to demo.txt")
	with open("demo.txt", "w", encoding="utf-8") as f:
		f.write(result["text"])

elif input_choice == "2":
	input_file = input("Give filename : ")
	if not input_file.endswith(".mp3"):
		print("Not MP3. Quitting ...")
		exit()
	result = model.transcribe(input_file)
	name_without_ext = os.path.splitext(input_file)[0]
	output_filename = f"{name_without_ext}-{output_model}.txt"
	with open(output_filename, "w", encoding="utf-8") as f:
		f.write(result["text"])
	prGreen(f"Writing to {output_filename}")

elif input_choice == "3":
	prGreen("Starting loop ...\n")
	for filename in os.listdir("."):
		if filename.endswith(".mp3"):
			prYellow(f"Treating {filename}")
			result = model.transcribe(filename)
			name_without_ext = os.path.splitext(filename)[0]
			output_filename = f"{name_without_ext}-{output_model}.txt"
			with open(output_filename, "w", encoding="utf-8") as f:
                		f.write(result["text"])
			prGreen(f"writing to {output_filename}")

	prGreen("\nEnding loop ...")

