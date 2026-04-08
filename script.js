// Frontend Logic

document.addEventListener('DOMContentLoaded', function() {
    // Visitor count
    fetch('/api/visitor')
        .then(response => response.json())
        .then(data => {
            if (document.getElementById('visitor-count')) {
                document.getElementById('visitor-count').textContent = data.count;
            }
        })
        .catch(error => console.error('Error fetching visitor count:', error));

    // Contact form
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const name = document.getElementById('name').value;
            const email = document.getElementById('email').value;
            const message = document.getElementById('message').value;

            fetch('/api/contact', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ name, email, message }),
            })
            .then(response => response.json())
            .then(data => {
                alert(data.message);
                contactForm.reset();
            })
            .catch(error => {
                console.error('Error:', error);
                alert('Error sending message');
            });
        });
    }

    // Admin messages
    if (document.getElementById('messages-list')) {
        fetch('/api/messages')
            .then(response => response.json())
            .then(data => {
                const messagesList = document.getElementById('messages-list');
                data.messages.forEach(msg => {
                    const msgDiv = document.createElement('div');
                    msgDiv.className = 'message';
                    msgDiv.innerHTML = `
                        <strong>${msg.name} (${msg.email})</strong><br>
                        ${msg.message}<br>
                        <small>${new Date(msg.timestamp).toLocaleString()}</small>
                    `;
                    messagesList.appendChild(msgDiv);
                });
            })
            .catch(error => console.error('Error fetching messages:', error));
    }
});