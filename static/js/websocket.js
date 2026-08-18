// Centralized Socket.IO Client Wrapper
window.ChatSocket = (function() {
    let socket = null;
    let isConnected = false;

    function init() {
        if (socket) return socket;

        socket = io({
            transports: ['websocket', 'polling'],
            reconnectionAttempts: 10,
            reconnectionDelay: 1000
        });

        socket.on('connect', () => {
            isConnected = true;
            console.log('[Socket.IO] Connected with SID:', socket.id);
            const statusPill = document.getElementById('connection-status');
            if (statusPill) {
                statusPill.classList.remove('disconnected');
                statusPill.classList.add('connected');
                statusPill.innerHTML = '<i class="fa-solid fa-wifi"></i> Connected';
            }
        });

        socket.on('disconnect', () => {
            isConnected = false;
            console.warn('[Socket.IO] Disconnected');
            const statusPill = document.getElementById('connection-status');
            if (statusPill) {
                statusPill.classList.remove('connected');
                statusPill.classList.add('disconnected');
                statusPill.innerHTML = '<i class="fa-solid fa-wifi-slash"></i> Disconnected';
            }
        });

        socket.on('new_notification', (data) => {
            if (window.showToast) {
                window.showToast(data.message, 'info');
            }
        });

        return socket;
    }

    function joinRoom(roomId) {
        if (!socket) init();
        socket.emit('join_room', { room_id: roomId });
    }

    function leaveRoom(roomId) {
        if (!socket) return;
        socket.emit('leave_room', { room_id: roomId });
    }

    function sendRoomMessage(roomId, content) {
        if (!socket) init();
        socket.emit('send_message', { room_id: roomId, content: content });
    }

    function sendDirectMessage(recipientId, content) {
        if (!socket) init();
        socket.emit('send_dm', { recipient_id: recipientId, content: content });
    }

    function updateStatus(status) {
        if (!socket) init();
        socket.emit('status_change', { status: status });
    }

    return {
        getSocket: init,
        joinRoom: joinRoom,
        leaveRoom: leaveRoom,
        sendRoomMessage: sendRoomMessage,
        sendDirectMessage: sendDirectMessage,
        updateStatus: updateStatus
    };
})();
