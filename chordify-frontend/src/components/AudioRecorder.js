import React, { useState, useRef } from 'react';

function AudioRecorder() {
  const [recording, setRecording] = useState(false);
  const [audioUrl, setAudioUrl] = useState(null);
  const [result, setResult] = useState(null); // Результат анализа от сервера
  const mediaRecorderRef = useRef(null);
  const audioChunksRef = useRef([]);

  // Запускаем запись аудио
  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      mediaRecorderRef.current = new MediaRecorder(stream);
      mediaRecorderRef.current.ondataavailable = event => {
        if (event.data.size > 0) {
          audioChunksRef.current.push(event.data);
        }
      };
      mediaRecorderRef.current.onstop = handleStop;
      mediaRecorderRef.current.start();
      setRecording(true);
    } catch (error) {
      console.error("Ошибка доступа к микрофону:", error);
    }
  };

  // Останавливаем запись аудио
  const stopRecording = () => {
    if (mediaRecorderRef.current) {
      mediaRecorderRef.current.stop();
      setRecording(false);
    }
  };

  // Обработка завершения записи
  const handleStop = () => {
    // Объединяем полученные аудиочанки в один Blob
    const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/wav' });
    // Создаем временный URL для Blob, чтобы можно было прослушать запись
    const url = URL.createObjectURL(audioBlob);
    setAudioUrl(url);
    audioChunksRef.current = [];

    // Формируем FormData и отправляем аудиофайл на сервер для анализа
    const formData = new FormData();
    formData.append('file', audioBlob, 'recorded_audio.wav');

        fetch('http://127.0.0.1:8000/analyze-audio', {
        method: 'POST',
        body: formData,
    })
      .then(async response => {
        const contentType = response.headers.get('content-type');

        if (!response.ok) {
          const errorText = await response.text();
          throw new Error(`Ошибка сервера (${response.status}): ${errorText}`);
        }

        if (contentType && contentType.includes("application/json")) {
          const data = await response.json();
          console.log("Ответ от сервера:", data);
          setResult(data);
        } else {
          throw new Error("Сервер вернул ответ не в формате JSON");
        }
      })
      .catch(error => {
        console.error("Ошибка отправки аудио:", error);
        setResult({ error: error.message });
      });

  };

  return (
    <div>
      <h2>Record audio and recognize accord</h2>
      <button onClick={startRecording} disabled={recording}>
        Start
      </button>
      <button onClick={stopRecording} disabled={!recording}>
        Stop
      </button>
      
      {audioUrl && (
        <div>
          <p>Listen audio:</p>
          <audio src={audioUrl} controls />
          <br />
          <a href={audioUrl} download="recorded_audio.wav">
            Dowland audio
          </a>
        </div>
      )}

      {result && result.error && (
      <p style={{ color: 'red' }}>Erroe: {result.error}</p>
      )}

      {result && result.detected_chord && (
        <div>
          <h3>Result of analyze</h3>
          <p>Detected chord: <b>{result.detected_chord}</b></p>
          <p>Recomended progression: <b>{result.recommended_progression.join(' → ')}</b></p>
        </div>
      )}

          </div>
  );
}

export default AudioRecorder;
