import React from 'react';
import AudioRecorder from './components/AudioRecorder';
// import ChordsPlayer from './components/ChordsPlayer';

function App() {
  return (
    <div className="App">
      <h1>Chordify AI Client</h1>
      <AudioRecorder />
      {/* Можно оставить ChordsPlayer, если он нужен для отображения результатов */}
      {/* <ChordsPlayer /> */}
    </div>
  );
}

export default App;
