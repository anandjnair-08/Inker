from arduino.app_utils import App, Bridge
from arduino.app_bricks.video_objectdetection import VideoObjectDetection


# Initialize detector with custom confidence and debounce settings
video_detector = VideoObjectDetection(confidence=0.4, debounce_sec=1.5)

# Callback when a "person" is detecte
def on_thumbsup_detected():
    print("Thumbs up detected in the video stream!")
    Bridge.call("detected_label", "good")

def on_five_detected():
    print("Five detected in the video stream!")
    Bridge.call("detected_label", "five")

def on_neutralfist_detected():
    print("Fist detected in the video stream!")
    Bridge.call("detected_label", "neut")

def on_peace_detected():
    print("Peace detected in the video stream!")
    Bridge.call("detected_label", "peace")
    
video_detector.on_detect("good", on_thumbsup_detected)

video_detector.on_detect("five", on_five_detected)

video_detector.on_detect("peace", on_peace_detected)

video_detector.on_detect("neut", on_neutralfist_detected)
# Callback for all detections (takes one dict argument)
#def on_all_detections(detections: dict):
    # Example: {"person": [{"confidence": 0.87, "bounding_box_xyxy": (10, 20, 110, 220)}]}
 #   print("All detections:", detections)

#video_detector.on_detect_all(on_all_detections)

# Run the application (keeps the video detection loop active)
App.run()