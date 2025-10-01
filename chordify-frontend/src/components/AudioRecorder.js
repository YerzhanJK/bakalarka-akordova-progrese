import React, { useState, useRef } from 'react';

function AudioRecorder() {
  const [recording, setRecording] = useState(false);
  const [audioUrl, setAudioUrl] = useState(null);
  const [result, setResult] = useState(null);
  const [prompt, setPrompt] = useState('');
  const [aiResponse, setAIResponse] = useState('');
  const mediaRecorderRef = useRef(null);
  const audioChunksRef = useRef([]);

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      mediaRecorderRef.current = new MediaRecorder(stream);
      audioChunksRef.current = [];

      mediaRecorderRef.current.ondataavailable = (event) => {
        if (event.data.size > 0) {
          audioChunksRef.current.push(event.data);
        }
      };

      mediaRecorderRef.current.onstop = handleStop;
      mediaRecorderRef.current.start();
      setRecording(true);
    } catch (err) {
      console.error('🎤 Microphone access error:', err);
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current) {
      mediaRecorderRef.current.stop();
      setRecording(false);
    }
  };

  const handleStop = () => {
    const blob = new Blob(audioChunksRef.current, { type: 'audio/wav' });
    const url = URL.createObjectURL(blob);
    setAudioUrl(url);

    const formData = new FormData();
    formData.append('audio', blob);

    fetch('http://127.0.0.1:8000/analyze-audio', {
      method: 'POST',
      body: formData,
    })
      .then((res) => res.json())
      .then((data) => {
        console.log("Backend response:", data);
        setResult(data);
        setAIResponse(''); // сброс AI-ответа при новом анализе
      })
      .catch((err) => {
        console.error('❌ Error analyzing audio:', err);
        setResult({ error: 'Analysis failed.' });
      });
  };

  const handleAskAI = () => {
    if (!result?.detected_chord) {
      alert('Please record and analyze an audio file first.');
      return;
    }

    const formData = new FormData();
    formData.append('prompt', prompt);
    formData.append('chord', result.detected_chord);

    fetch('http://127.0.0.1:8000/ask-openrouter', {
      method: 'POST',
      body: formData,
    })
      .then((res) => res.json())
      .then((data) => setAIResponse(data.response))
      .catch((err) => {
        console.error('❌ AI request failed:', err);
        setAIResponse('AI response failed.');
      });
  };

  return (
    <div className="container mt-4">
      <h2 className="mb-3">🎙️ Record Audio and Detect Chord</h2>

      <div className="mb-3">
        <label htmlFor="prompt" className="form-label">
          Prompt (e.g., blues, jazz, sad...)
        </label>
        <input
          type="text"
          id="prompt"
          value={prompt}
          onChange={(e) => setPrompt(e.target.value)}
          className="form-control"
          placeholder="Enter mood or genre"
        />
      </div>

      <div className="mb-3">
        <button onClick={startRecording} disabled={recording} className="btn btn-success me-2">
          ▶️ Start
        </button>
        <button onClick={stopRecording} disabled={!recording} className="btn btn-danger">
          ⏹️ Stop
        </button>
      </div>

      {audioUrl && (
        <div className="mb-3">
          <p>🎧 Playback:</p>
          <audio controls src={audioUrl}></audio>
        </div>
      )}

      {result?.error && (
        <div className="alert alert-danger">
          <strong>❌ Error:</strong> {result.error}
        </div>
      )}

      {result?.detected_chord && (
        <div className="alert alert-primary">
          <h4>🎼 Detected Chord: <strong>{result.detected_chord}</strong></h4>

          {result.recommended_progression?.length > 0 && (
            <p><strong>Suggested progression:</strong> {result.recommended_progression.join(' → ')}</p>
          )}

          <button onClick={handleAskAI} className="btn btn-warning mt-2">
            💡 Ask AI for progression
          </button>
        </div>
      )}

      {aiResponse && (
        <div className="alert alert-secondary mt-3">
          <h5>🧠 AI Response</h5>
          <p className="mb-0">{aiResponse}</p>
        </div>
      )}
    </div>
  );
}

export default AudioRecorder;
