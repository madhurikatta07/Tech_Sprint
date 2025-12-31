import React, { useState } from "react";
import { Box, Heading } from "@chakra-ui/react";
import VoiceRecorder from "./components/VoiceRecorder";
import JobList from "./components/JobList";
import SkillCamera from "./components/SkillCamera";

function App() {
  const [jobs, setJobs] = useState([]);

  return (
    <Box minH="100vh" p={4} textAlign="center" bgGradient="linear(to-br, blue.800, purple.700)">
      <Heading mb={6} color="yellow.300">Voice Bridge</Heading>
      <VoiceRecorder onJobsFound={setJobs} />
      <JobList jobs={jobs} />
      <SkillCamera />
    </Box>
  );
}

export default App;
