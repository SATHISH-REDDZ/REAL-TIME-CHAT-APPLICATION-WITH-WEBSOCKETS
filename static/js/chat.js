document.addEventListener('DOMContentLoaded', () => {
    const socket = window.ChatSocket.getSocket();
    const currentUserId = parseInt(document.getElementById('current-user-id').value);
    const currentUsername = document.getElementById('current-username').value;

    let currentTargetType = 'room'; // 'room' or 'user'
    let currentTargetId = 1;        // room_id or recipient_id
    let currentTargetName = 'General';
    let isMuted = false;

    // Web Audio Sound Engine for Notification Chimes
    const audioCtx = new (window.AudioContext || window.webkitAudioContext)();

    function playNotificationSound() {
        if (isMuted || audioCtx.state === 'suspended') return;
        try {
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.type = 'sine';
            osc.frequency.setValueAtTime(587.33, audioCtx.currentTime); // D5
            osc.frequency.exponentialRampToValueAtTime(880, audioCtx.currentTime + 0.15); // A5
            gain.gain.setValueAtTime(0.15, audioCtx.currentTime);
            gain.gain.exponentialRampToValueAtTime(0.01, audioCtx.currentTime + 0.3);
            osc.connect(gain);
            gain.connect(audioCtx.destination);
            osc.start();
            osc.stop(audioCtx.currentTime + 0.3);
        } catch (e) {
            console.warn('Audio play error:', e);
        }
    }

    // Audio Toggle
    const audioToggleBtn = document.getElementById('audio-toggle-btn');
    const audioIcon = document.getElementById('audio-icon');
    if (audioToggleBtn) {
        audioToggleBtn.addEventListener('click', () => {
            isMuted = !isMuted;
            if (audioCtx.state === 'suspended') audioCtx.resume();
            if (isMuted) {
                audioIcon.className = 'fa-solid fa-volume-xmark';
                window.showToast('Notifications muted', 'info');
            } else {
                audioIcon.className = 'fa-solid fa-volume-high';
                window.showToast('Notifications unmuted', 'info');
                playNotificationSound();
            }
        });
    }

    // Mobile Sidebar Drawer
    const sidebarEl = document.getElementById('app-sidebar');
    const sidebarOverlay = document.getElementById('sidebar-overlay');
    const mobileToggleBtn = document.getElementById('mobile-toggle-btn');
    const closeSidebarBtn = document.getElementById('close-sidebar-btn');

    function toggleSidebar(open) {
        if (open) {
            sidebarEl.classList.add('open');
            sidebarOverlay.classList.add('open');
        } else {
            sidebarEl.classList.remove('open');
            sidebarOverlay.classList.remove('open');
        }
    }

    if (mobileToggleBtn) mobileToggleBtn.onclick = () => toggleSidebar(true);
    if (closeSidebarBtn) closeSidebarBtn.onclick = () => toggleSidebar(false);
    if (sidebarOverlay) sidebarOverlay.onclick = () => toggleSidebar(false);

    // Sidebar Live Search Input
    const sidebarSearchInput = document.getElementById('sidebar-search-input');
    if (sidebarSearchInput) {
        sidebarSearchInput.addEventListener('input', (e) => {
            const query = e.target.value.toLowerCase().trim();
            
            // Filter Rooms
            const roomItems = roomListEl.querySelectorAll('.nav-item');
            roomItems.forEach(item => {
                const text = item.innerText.toLowerCase();
                item.style.display = text.includes(query) ? 'flex' : 'none';
            });

            // Filter Users
            const userItems = userListEl.querySelectorAll('.nav-item');
            userItems.forEach(item => {
                const text = item.innerText.toLowerCase();
                item.style.display = text.includes(query) ? 'flex' : 'none';
            });
        });
    }

    const roomListEl = document.getElementById('room-list');
    const userListEl = document.getElementById('user-list');
    const messagesFeedEl = document.getElementById('messages-feed');
    const messageFormEl = document.getElementById('message-form');
    const messageInputEl = document.getElementById('message-input');
    const chatTitleEl = document.getElementById('chat-title');
    const chatDescEl = document.getElementById('chat-desc');
    const chatHeaderAvatarEl = document.getElementById('chat-header-avatar');
    const onlineCountEl = document.getElementById('online-count');

    // Create Room Modal Elements
    const createRoomModal = document.getElementById('create-room-modal');
    const openCreateRoomBtn = document.getElementById('open-create-room-btn');
    const closeModalBtn = document.getElementById('close-modal-btn');
    const cancelRoomBtn = document.getElementById('cancel-room-btn');
    const createRoomForm = document.getElementById('create-room-form');

    // Fetch initial user list and join default room
    loadUsers();
    setupRoomListeners();

    // Check if first room item exists
    const activeRoomItem = roomListEl.querySelector('.nav-item.active');
    if (activeRoomItem) {
        currentTargetId = parseInt(activeRoomItem.dataset.roomId);
        currentTargetName = activeRoomItem.dataset.roomName;
        window.ChatSocket.joinRoom(currentTargetId);
        loadRoomMessages(currentTargetId);
    }

    // Socket Event Handlers
    socket.on('new_message', (msg) => {
        if (currentTargetType === 'room' && msg.room_id === currentTargetId) {
            appendMessage(msg);
            if (msg.sender_id !== currentUserId) playNotificationSound();
        }
    });

    socket.on('new_direct_message', (msg) => {
        if (currentTargetType === 'user' && 
           (msg.sender_id === currentTargetId || (msg.sender_id === currentUserId && currentTargetId === msg.recipient_id))) {
            appendMessage(msg);
            if (msg.sender_id !== currentUserId) playNotificationSound();
        } else if (msg.sender_id !== currentUserId) {
            playNotificationSound();
            window.showToast(`New DM from ${msg.sender_username}`, 'info');
        }
    });

    socket.on('user_presence_change', (data) => {
        updateUserPresenceUI(data.user_id, data.status);
    });

    // Form Submit Listener
    if (messageFormEl) {
        messageFormEl.addEventListener('submit', (e) => {
            e.preventDefault();
            const content = messageInputEl.value.trim();
            if (!content) return;

            if (audioCtx.state === 'suspended') audioCtx.resume();

            if (currentTargetType === 'room') {
                window.ChatSocket.sendRoomMessage(currentTargetId, content);
            } else {
                window.ChatSocket.sendDirectMessage(currentTargetId, content);
            }
            messageInputEl.value = '';
        });
    }

    // Room Selection
    function setupRoomListeners() {
        const roomItems = roomListEl.querySelectorAll('.nav-item');
        roomItems.forEach(item => {
            item.onclick = () => {
                const roomId = parseInt(item.dataset.roomId);
                const roomName = item.dataset.roomName;
                const isPrivate = item.dataset.private === 'true';

                if (currentTargetType === 'room') {
                    window.ChatSocket.leaveRoom(currentTargetId);
                }
                
                roomListEl.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
                userListEl.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
                item.classList.add('active');

                currentTargetType = 'room';
                currentTargetId = roomId;
                currentTargetName = roomName;

                chatTitleEl.innerText = `# ${roomName}`;
                chatHeaderAvatarEl.innerHTML = isPrivate ? '<i class="fa-solid fa-lock"></i>' : '#';
                chatDescEl.innerText = `${isPrivate ? 'Private Channel' : 'Public Channel'} #${roomName}`;
                messageInputEl.placeholder = `Type message into #${roomName}...`;

                window.ChatSocket.joinRoom(roomId);
                loadRoomMessages(roomId);
                toggleSidebar(false);
            };
        });
    }

    // Socket Typing & Reaction Handlers
    const typingIndicatorBar = document.getElementById('typing-indicator-bar');
    const typingText = document.getElementById('typing-text');

    socket.on('user_typing', (data) => {
        if ((data.target_type === 'room' && data.target_id === currentTargetId && currentTargetType === 'room') ||
            (data.target_type === 'user' && data.target_id === currentUserId && currentTargetType === 'user' && currentTargetId === data.user_id)) {
            typingText.innerText = `${data.username} is typing...`;
            typingIndicatorBar.style.display = 'flex';
            scrollToBottom();
        }
    });

    socket.on('user_stop_typing', (data) => {
        typingIndicatorBar.style.display = 'none';
    });

    socket.on('message_reaction_updated', (data) => {
        const msgCard = document.querySelector(`[data-message-id="${data.message_id}"]`);
        if (msgCard) {
            let reactBar = msgCard.querySelector('.reaction-bar');
            if (!reactBar) {
                reactBar = document.createElement('div');
                reactBar.className = 'reaction-bar';
                msgCard.querySelector('.message-body').appendChild(reactBar);
            }
            reactBar.innerHTML = '';
            for (const [emoji, count] of Object.entries(data.reactions)) {
                const chip = document.createElement('span');
                chip.className = 'reaction-chip';
                chip.innerHTML = `${emoji} ${count}`;
                chip.onclick = () => window.ChatSocket.getSocket().emit('add_reaction', { message_id: data.message_id, reaction: emoji });
                reactBar.appendChild(chip);
            }
        }
    });

    // Input Typing Emission
    let typingTimeout = null;
    if (messageInputEl) {
        messageInputEl.addEventListener('input', () => {
            socket.emit('typing', { target_type: currentTargetType, target_id: currentTargetId });
            clearTimeout(typingTimeout);
            typingTimeout = setTimeout(() => {
                socket.emit('stop_typing', { target_type: currentTargetType, target_id: currentTargetId });
            }, 2000);
        });
    }

    // Form Submit Listener
    if (messageFormEl) {
        messageFormEl.addEventListener('submit', (e) => {
            e.preventDefault();
            const content = messageInputEl.value.trim();
            if (!content) return;

            if (audioCtx.state === 'suspended') audioCtx.resume();

            socket.emit('stop_typing', { target_type: currentTargetType, target_id: currentTargetId });

            if (currentTargetType === 'room') {
                window.ChatSocket.sendRoomMessage(currentTargetId, content);
            } else {
                window.ChatSocket.sendDirectMessage(currentTargetId, content);
            }
            messageInputEl.value = '';
        });
    }

    // User Profile Modal Elements
    const userProfileModal = document.getElementById('user-profile-modal');
    const closeUserModalBtn = document.getElementById('close-user-modal-btn');
    const modalUserAvatar = document.getElementById('modal-user-avatar');
    const modalUserName = document.getElementById('modal-user-name');
    const modalUserEmail = document.getElementById('modal-user-email');
    const modalUserBio = document.getElementById('modal-user-bio');
    const modalUserPresence = document.getElementById('modal-user-presence');
    const modalSendDmBtn = document.getElementById('modal-send-dm-btn');

    let selectedModalUserId = null;

    if (closeUserModalBtn) {
        closeUserModalBtn.onclick = () => userProfileModal.style.display = 'none';
    }

    function openUserProfileModal(userId) {
        fetch(`/api/users/${userId}`)
            .then(res => res.json())
            .then(u => {
                if (u.id) {
                    selectedModalUserId = u.id;
                    const initials = u.username.substring(0, 2).toUpperCase();
                    modalUserAvatar.innerHTML = `${initials}<span class="presence-dot ${u.status || 'offline'}" id="modal-user-presence"></span>`;
                    modalUserName.innerText = u.username;
                    modalUserEmail.innerText = u.email;
                    modalUserBio.innerText = u.bio || 'No bio provided.';
                    userProfileModal.style.display = 'flex';
                }
            });
    }

    if (modalSendDmBtn) {
        modalSendDmBtn.onclick = () => {
            if (selectedModalUserId) {
                userProfileModal.style.display = 'none';
                selectUserDM(selectedModalUserId, modalUserName.innerText);
            }
        };
    }

    // User / DM Selection
    function selectUserDM(userId, username, status) {
        if (currentTargetType === 'room') {
            window.ChatSocket.leaveRoom(currentTargetId);
        }

        roomListEl.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));
        userListEl.querySelectorAll('.nav-item').forEach(i => i.classList.remove('active'));

        const targetUserItem = userListEl.querySelector(`[data-user-id="${userId}"]`);
        if (targetUserItem) targetUserItem.classList.add('active');

        currentTargetType = 'user';
        currentTargetId = userId;
        currentTargetName = username;

        const initials = username.substring(0, 2).toUpperCase();
        chatTitleEl.innerText = `@${username}`;
        chatHeaderAvatarEl.innerHTML = initials;
        chatDescEl.innerText = `Direct Message with ${username}`;
        messageInputEl.placeholder = `Message @${username}...`;

        loadDirectMessages(userId);
        toggleSidebar(false);
    }

    // Load Room Messages REST
    function loadRoomMessages(roomId) {
        messagesFeedEl.innerHTML = '<div class="loading-spinner" style="text-align:center; padding: 20px; color: var(--text-dim);"><i class="fa-solid fa-spinner fa-spin"></i> Loading messages...</div>';
        fetch(`/api/messages/${roomId}`)
            .then(res => res.json())
            .then(messages => {
                messagesFeedEl.innerHTML = '';
                if (Array.isArray(messages)) {
                    if (messages.length === 0) {
                        messagesFeedEl.innerHTML = '<div class="empty-state" style="text-align:center; padding: 40px; color: var(--text-dim);"><i class="fa-regular fa-paper-plane" style="font-size:2rem; margin-bottom:10px; display:block;"></i>No messages here yet. Send the first message!</div>';
                    } else {
                        messages.forEach(msg => appendMessage(msg));
                    }
                    scrollToBottom();
                }
            })
            .catch(err => {
                console.error(err);
                messagesFeedEl.innerHTML = '<div class="error-msg" style="color:var(--danger); text-align:center;">Failed to load messages</div>';
            });
    }

    // Load Direct Messages REST
    function loadDirectMessages(otherUserId) {
        messagesFeedEl.innerHTML = '<div class="loading-spinner" style="text-align:center; padding: 20px; color: var(--text-dim);"><i class="fa-solid fa-spinner fa-spin"></i> Loading conversation...</div>';
        fetch(`/api/conversations/${otherUserId}/messages`)
            .then(res => res.json())
            .then(data => {
                messagesFeedEl.innerHTML = '';
                if (data.messages && Array.isArray(data.messages)) {
                    if (data.messages.length === 0) {
                        messagesFeedEl.innerHTML = '<div class="empty-state" style="text-align:center; padding: 40px; color: var(--text-dim);"><i class="fa-solid fa-comments" style="font-size:2rem; margin-bottom:10px; display:block;"></i>Start a direct conversation with @' + escapeHTML(currentTargetName) + '</div>';
                    } else {
                        data.messages.forEach(msg => appendMessage(msg));
                    }
                    scrollToBottom();
                }
            })
            .catch(err => {
                console.error(err);
                messagesFeedEl.innerHTML = '<div class="error-msg" style="color:var(--danger); text-align:center;">Failed to load conversation</div>';
            });
    }

    // Append Message to UI
    function appendMessage(msg) {
        // Remove empty state if present
        const emptyState = messagesFeedEl.querySelector('.empty-state');
        if (emptyState) emptyState.remove();

        const isOwn = (msg.sender_id === currentUserId);
        const card = document.createElement('div');
        card.className = `message-card ${isOwn ? 'own-message' : ''}`;
        card.dataset.messageId = msg.id;

        const initials = msg.sender_username ? msg.sender_username.substring(0, 2).toUpperCase() : 'U';
        const timeStr = msg.created_at ? new Date(msg.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : '';

        card.innerHTML = `
            <div class="user-avatar sm" style="cursor:pointer;" title="View Profile">${initials}</div>
            <div class="message-body">
                <div class="msg-header">
                    <span class="msg-author" style="cursor:pointer;">${escapeHTML(msg.sender_username)}</span>
                    ${isOwn ? '<span class="own-badge">YOU</span>' : ''}
                    <span class="msg-time">${timeStr}</span>
                    <div class="msg-actions">
                        <button class="action-emoji-btn" title="Like">👍</button>
                        <button class="action-emoji-btn" title="Love">❤️</button>
                        <button class="action-emoji-btn" title="Fire">🔥</button>
                        <button class="action-emoji-btn" title="Laugh">😂</button>
                    </div>
                </div>
                <div class="msg-content">${escapeHTML(msg.content)}</div>
            </div>
        `;

        // Profile Click Listener
        const avatarEl = card.querySelector('.user-avatar');
        const authorEl = card.querySelector('.msg-author');
        if (avatarEl) avatarEl.onclick = () => openUserProfileModal(msg.sender_id);
        if (authorEl) authorEl.onclick = () => openUserProfileModal(msg.sender_id);

        // Emoji Buttons Listeners
        const emojiBtns = card.querySelectorAll('.action-emoji-btn');
        emojiBtns.forEach(btn => {
            btn.onclick = () => {
                socket.emit('add_reaction', { message_id: msg.id, reaction: btn.innerText });
            };
        });

        messagesFeedEl.appendChild(card);
        scrollToBottom();
    }

    // Load Users List REST
    function loadUsers() {
        fetch('/api/users')
            .then(res => res.json())
            .then(users => {
                userListEl.innerHTML = '';
                let activeCount = 0;
                if (Array.isArray(users)) {
                    users.forEach(u => {
                        if (u.id === currentUserId) return;
                        if (u.status === 'online') activeCount++;
                        
                        const initials = u.username.substring(0, 2).toUpperCase();
                        const li = document.createElement('li');
                        li.className = 'nav-item';
                        li.dataset.userId = u.id;
                        li.dataset.username = u.username;
                        li.innerHTML = `
                            <div class="user-avatar sm">
                                ${initials}
                                <span class="presence-dot ${u.status || 'offline'}"></span>
                            </div>
                            <span class="nav-label">${escapeHTML(u.username)}</span>
                        `;
                        li.onclick = () => selectUserDM(u.id, u.username, u.status);
                        userListEl.appendChild(li);
                    });
                }
                if (onlineCountEl) onlineCountEl.innerText = `${activeCount} online`;
            });
    }

    function updateUserPresenceUI(userId, status) {
        const item = userListEl.querySelector(`[data-user-id="${userId}"]`);
        if (item) {
            const dot = item.querySelector('.presence-dot');
            if (dot) {
                dot.className = `presence-dot ${status}`;
            }
        }
        // Recalculate online count
        const onlineDots = userListEl.querySelectorAll('.presence-dot.online');
        if (onlineCountEl) onlineCountEl.innerText = `${onlineDots.length} online`;
    }

    function scrollToBottom() {
        const container = document.getElementById('messages-container');
        if (container) {
            container.scrollTop = container.scrollHeight;
        }
    }

    function escapeHTML(str) {
        if (!str) return '';
        return str.replace(/[&<>'"]/g, 
            tag => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;' }[tag] || tag)
        );
    }

    // Modal Events
    if (openCreateRoomBtn) {
        openCreateRoomBtn.onclick = () => createRoomModal.style.display = 'flex';
    }
    if (closeModalBtn) {
        closeModalBtn.onclick = () => createRoomModal.style.display = 'none';
    }
    if (cancelRoomBtn) {
        cancelRoomBtn.onclick = () => createRoomModal.style.display = 'none';
    }

    if (createRoomForm) {
        createRoomForm.onsubmit = (e) => {
            e.preventDefault();
            const name = document.getElementById('room-name').value;
            const description = document.getElementById('room-desc').value;
            const room_type = document.getElementById('room-type').value;

            fetch('/api/rooms', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ name, description, room_type })
            })
            .then(res => res.json())
            .then(data => {
                if (data.id) {
                    window.showToast(`Room #${data.name} created!`, 'success');
                    createRoomModal.style.display = 'none';
                    // Add room to sidebar list
                    const li = document.createElement('li');
                    li.className = 'nav-item';
                    li.dataset.roomId = data.id;
                    li.dataset.roomName = data.name;
                    li.dataset.private = data.is_private ? 'true' : 'false';
                    li.innerHTML = `
                        <span class="room-prefix">${data.is_private ? '<i class="fa-solid fa-lock"></i>' : '#'}</span>
                        <span class="nav-label">${escapeHTML(data.name)}</span>
                        ${data.is_private ? '<span class="private-badge">Private</span>' : ''}
                    `;
                    roomListEl.appendChild(li);
                    setupRoomListeners();
                    li.click();
                } else {
                    window.showToast(data.error || 'Failed to create room', 'danger');
                }
            });
        };
    }
});

function changePresenceStatus(newStatus) {
    window.ChatSocket.updateStatus(newStatus);
    const myDot = document.getElementById('my-presence-dot');
    if (myDot) {
        myDot.className = `presence-dot ${newStatus}`;
    }
}

