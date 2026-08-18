document.addEventListener('DOMContentLoaded', () => {
    const profileForm = document.querySelector('.profile-form');
    if (profileForm) {
        profileForm.addEventListener('submit', () => {
            window.showToast('Saving profile updates...', 'info');
        });
    }
});
