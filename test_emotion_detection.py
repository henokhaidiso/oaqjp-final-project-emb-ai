
import json
import unittest
from unittest.mock import patch, Mock

from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_emotion_scores(self, mock_post):
        mock_response = Mock()

        mock_response.text = json.dumps({
            "emotionPredictions": [
                {
                    "emotion": {
                        "anger": 0.05,
                        "disgust": 0.02,
                        "fear": 0.10,
                        "joy": 0.80,
                        "sadness": 0.03
                    }
                }
            ]
        })

        mock_post.return_value = mock_response

        result = emotion_detector("I am very happy!")

        self.assertEqual(result["anger"], 0.05)
        self.assertEqual(result["disgust"], 0.02)
        self.assertEqual(result["fear"], 0.10)
        self.assertEqual(result["joy"], 0.80)
        self.assertEqual(result["sadness"], 0.03)

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_emotion(self, mock_post):
        mock_response = Mock()

        mock_response.text = json.dumps({
            "emotionPredictions": [
                {
                    "emotion": {
                        "anger": 0.05,
                        "disgust": 0.02,
                        "fear": 0.10,
                        "joy": 0.80,
                        "sadness": 0.03
                    }
                }
            ]
        })

        mock_post.return_value = mock_response

        result = emotion_detector("I am very happy!")

        self.assertEqual(result["dominant_emotion"], "joy")


if __name__ == "__main__":
    unittest.main()
