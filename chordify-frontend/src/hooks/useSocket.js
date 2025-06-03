// hooks/useSocket.js
import { useEffect, useState } from "react";
import { io } from "socket.io-client";

export const useSocket = (serverPath, options = {}) => {
  const [socket, setSocket] = useState(null);

  useEffect(() => {
    const newSocket = io(serverPath, options);
    setSocket(newSocket);
    
    // Отключаем сокет при размонтировании
    return () => {
      newSocket.disconnect();
    };
  }, [serverPath, options]);

  return socket;
};
