import wave
with wave.open("essai.wav","wb") as w:
    w.setparams((1,2,16000,0,"NONE","not compressed"))
    w.writeframes(bytes(8000))
