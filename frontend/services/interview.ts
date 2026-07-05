import { api } from "./api";

export const interviewService = {
  create: (data: { title: string; type: string; role: string; company: string; difficulty: string }) =>
    api.post("/api/interviews/create", data),
  list: () => api.get("/interviews/api/list"),
  get: (id: number) => api.get(`/interviews/api/${id}`),
  getQuestions: (id: number) => api.get(`/interviews/api/${id}/questions`),
  submitAnswer: (interviewId: number, questionId: number, answerText: string, timeTaken?: number) =>
    api.post(`/api/interviews/${interviewId}/answer`, { question_id: questionId, answer_text: answerText, time_taken: timeTaken }),
  generateReport: (interviewId: number) => api.post(`/api/interviews/${interviewId}/report`),
};
