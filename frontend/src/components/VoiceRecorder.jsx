import React, { useState } from "react";
import SpeechRecognition, { useSpeechRecognition } from "react-speech-recognition";
import axios from "axios";
import { Box, Button, Text, VStack } from "@chakra-ui/react";

const VoiceRecorder = () => {
  const { transcript, listening, resetTranscript } = useSpeechRecognition();
  const [responseText, setResponseText] = useState("");

  const startListening = () => {
    resetTranscript();
    SpeechRecognition.startListening({
      language: "te-IN",
      continuous: false
    });
  };

  const stopListening = async () => {
    SpeechRecognition.stopListening();

    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/analyze-voice/",
        { text: transcript }
      );

      const reply = res.data.response;
      setResponseText(reply);

      // 🔊 FIXED VOICE OUTPUT
      speechSynthesis.cancel(); // VERY IMPORTANT
      const utterance = new SpeechSynthesisUtterance(reply);
      utterance.lang = "te-IN";
      utterance.rate = 1;
      utterance.pitch = 1;

      speechSynthesis.speak(utterance);

    } catch (err) {
      console.error("Error:", err);
    }
  };

  return (
    <VStack spacing={4} mt={10}>
      <Button colorScheme="blue" onClick={startListening}>
        🎤 Start Speaking
      </Button>

      <Button colorScheme="green" onClick={stopListening}>
        🛑 Stop & Get Answer
      </Button>

      <Box>
        <Text>🎧 Listening: {listening ? "Yes" : "No"}</Text>
        <Text mt={2}>🗣 You Said: {transcript}</Text>
        <Text mt={4} fontSize="xl" color="yellow.300">
          🤖 AI Reply: {responseText}
        </Text>
      </Box>
    </VStack>
  );
};

export default VoiceRecorder;
