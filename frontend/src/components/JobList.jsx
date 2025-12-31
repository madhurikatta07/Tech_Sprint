import React from "react";
import { Box, Text, VStack } from "@chakra-ui/react";

const JobList = ({ jobs }) => {
  if (!jobs || jobs.length === 0) return <Text>No jobs found</Text>;

  return (
    <VStack spacing={3} mt={5}>
      {jobs.map((job, idx) => (
        <Box key={idx} p={4} w="80%" borderRadius="lg" bg="whiteAlpha.200" boxShadow="md">
          <Text fontSize="lg"><strong>Type:</strong> {job.Job_Type}</Text>
          <Text fontSize="lg"><strong>Location:</strong> {job.Location}</Text>
          <Text fontSize="lg"><strong>Salary:</strong> {job.Salary}</Text>
          <Text fontSize="lg"><strong>Language:</strong> {job.Language_Spoken}</Text>
          <Text fontSize="lg"><strong>Safety:</strong> {job.Safety_Score}</Text>
        </Box>
      ))}
    </VStack>
  );
};

export default JobList;
