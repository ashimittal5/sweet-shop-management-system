const API_URL = "http://127.0.0.1:8000";
let token = "";

// LOGIN
async function login() {
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  const formData = new URLSearchParams();
  formData.append("username", username);
  formData.append("password", password);

  const response = await fetch(`${API_URL}/api/auth/login`, {
    method: "POST",
    headers: {
      "Content-Type": "application/x-www-form-urlencoded"
    },
    body: formData
  });

  const data = await response.json();

  if (response.ok) {
    token = data.access_token;
    document.getElementById("status").innerText = "Login successful ✅";
  } else {
    document.getElementById("status").innerText = "Invalid login ❌";
  }
}

// ADD SWEET (ADMIN)
async function addSweet() {
  if (!token) {
    alert("Please login first");
    return;
  }

  const name = document.getElementById("sweetName").value;
  const price = document.getElementById("sweetPrice").value;

  const response = await fetch(
    `${API_URL}/api/sweets/?name=${name}&price=${price}`,
    {
      method: "POST",
      headers: {
        "Authorization": `Bearer ${token}`
      }
    }
  );

  const data = await response.json();

  if (response.ok) {
    alert("Sweet added successfully 🍬");
  } else {
    alert("Error: " + JSON.stringify(data));
  }
}
