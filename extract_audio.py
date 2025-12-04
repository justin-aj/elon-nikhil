from moviepy import VideoFileClip

clip = VideoFileClip("input.mp4")
clip.audio.write_audiofile("output.wav")
clip.close()
