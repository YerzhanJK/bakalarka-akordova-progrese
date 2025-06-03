import React, { useEffect, useState, useMemo } from "react";
import { io } from "socket.io-client";

// Хук для подключения к сокету
export const useSocket = (serverPath, options = {}) => {
  // Мемоизация опций, чтобы избежать создания нового объекта при каждом рендере
  const memoizedOptions = useMemo(() => options, [JSON.stringify(options)]); // eslint-disable-line react-hooks/exhaustive-deps
  const [socket, setSocket] = useState(null);

  useEffect(() => {
    const newSocket = io(serverPath, memoizedOptions);
    setSocket(newSocket);

    return () => {
      newSocket.disconnect();
    };
  }, [serverPath, memoizedOptions]);

  return socket;
};

// Компонент, использующий хук для подключения и обмена сообщениями с сервером
const ChordsPlayer = () => {
  const socket = useSocket("http://127.0.0.1:8000", { path: "/my-socket" });
  const [chordResponse, setChordResponse] = useState(null);

  useEffect(() => {
    if (!socket) return;

    socket.on("connect", () => {
      console.log("Connected, socket ID:", socket.id);
      // Отправка сообщения серверу с аккордом "C"
      socket.emit("play_chord", { chord: "C" });
    });

    socket.on("chord_response", (data) => {
      console.log("Received response:", data);
      setChordResponse(data);
    });

    // Очистка обработчиков при размонтировании компонента
    return () => {
      socket.off("connect");
      socket.off("chord_response");
    };
  }, [socket]);

  return (
    <div>
      <h1>Chordify React Client</h1>
      <p>
        Answer from the server:{" "}
        {chordResponse ? JSON.stringify(chordResponse) : "Waiting for response..."}
      </p>
    </div>
  );
};

export default ChordsPlayer;
