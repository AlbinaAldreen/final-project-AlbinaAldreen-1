const express = require('express');               // used code from class notes and help from copilot
const session = require('express-session');
const axios = require('axios');
const bodyParser = require('body-parser');
const path = require('path');
const methodOverride = require('method-override');

const API_BASE = 'http://127.0.0.1:5000';

const app = express();
app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));
app.use(express.static(path.join(__dirname, 'public')));
app.use(bodyParser.urlencoded({ extended: true }));
app.use(bodyParser.json());
app.use(methodOverride('_method'));
app.use(session({
  secret: 'change_this_secret',
  resave: false,
  saveUninitialized: true,
  cookie: { httpOnly: true }
}));


function requireLogin(req, res, next) {
  if (req.session && req.session.isAuthenticated) {
    return next();
  }
  return res.redirect('/');
}


app.get('/', (req, res) => {
  res.render('login', { error: null });
});

// Login 
app.post('/login', async (req, res) => {
  try {
    const { username, password } = req.body;
    const resp = await axios.post(`${API_BASE}/login`, { username, password });

    if (resp.status === 200) {
      req.session.isAuthenticated = true;
      req.session.username = username;
      return res.redirect('/floors');
    }

    return res.render('login', { error: 'Invalid credentials' });
  } catch (err) {
    // 👇 Change this line
    return res.render('login', { error: 'Check credentials' });
  }
});

app.post('/logout', (req, res) => {
  req.session.destroy(() => {
    res.redirect('/');
  });
});


//Floors 
app.get('/floors', requireLogin, async (req, res) => {
  try {
    const floors = (await axios.get(`${API_BASE}/floors/all`)).data || [];
    res.render('floors', { floors });
  } catch (e) {
    res.render('floors', { floors: [], error: 'Failed to load floors' });
  }
});

app.post('/floors', requireLogin, async (req, res) => {
  const { level, name } = req.body;
  try {
    await axios.post(`${API_BASE}/floors/insert`, { level, name });
    res.redirect('/floors');
  } catch (e) {
    res.status(500).send('Error adding floor');
  }
});

app.post('/floors/:id/update', requireLogin, async (req, res) => {
  const { id } = req.params;
  const { level, name } = req.body;
  try {
    await axios.put(`${API_BASE}/floors/update`, { id, level, name });
    res.redirect('/floors');
  } catch (e) {
    res.status(500).send('Error updating floor');
  }
});

app.post('/floors/:id/delete', requireLogin, async (req, res) => {
  const { id } = req.params;
  try {
    await axios.delete(`${API_BASE}/floors/delete`, { data: { id } });
    res.redirect('/floors');
  } catch (e) {
    res.status(500).send('Error deleting floor');
  }
});

// Rooms
app.get('/rooms', requireLogin, async (req, res) => {
  try {
    const rooms = (await axios.get(`${API_BASE}/rooms/all`)).data || [];
    const floors = (await axios.get(`${API_BASE}/floors/all`)).data || [];
    res.render('rooms', { rooms, floors });
  } catch (e) {
    res.render('rooms', { rooms: [], floors: [], error: 'Failed to load rooms/floors' });
  }
});

app.post('/rooms', requireLogin, async (req, res) => {
  const { capacity, number, floor } = req.body;
  try {
    await axios.post(`${API_BASE}/rooms/insert`, { capacity, number, floor });
    res.redirect('/rooms');
  } catch (e) {
    res.status(500).send('Error adding room');
  }
});

app.post('/rooms/:id/update', requireLogin, async (req, res) => {
  const { id } = req.params;
  const { capacity, number, floor } = req.body;
  try {
    await axios.put(`${API_BASE}/rooms/update`, { id, capacity, number, floor });
    res.redirect('/rooms');
  } catch (e) {
    res.status(500).send('Error updating room');
  }
});

app.post('/rooms/:id/delete', requireLogin, async (req, res) => {
  const { id } = req.params;
  try {
    await axios.delete(`${API_BASE}/rooms/delete`, { data: { id } });
    res.redirect('/rooms');
  } catch (e) {
    res.status(500).send('Error deleting room');
  }
});

app.get('/residents', requireLogin, async (req, res) => {
  try {
    const residents = (await axios.get(`${API_BASE}/residents/all`)).data || [];
    const rooms = (await axios.get(`${API_BASE}/rooms/all`)).data || [];
    res.render('residents', { residents, rooms });
  } catch (e) {
    res.render('residents', { residents: [], rooms: [], error: 'Failed to load residents/rooms' });
  }
});

app.post('/residents', requireLogin, async (req, res) => {
  const { firstname, lastname, age, room } = req.body;
  try {
    await axios.post(`${API_BASE}/residents/insert`, { firstname, lastname, age, room });
    res.redirect('/residents');
  } catch (e) {
    res.status(500).send('Error adding resident');
  }
});

app.post('/residents/:id/update', requireLogin, async (req, res) => {
  const { id } = req.params;
  const { firstname, lastname, age, room } = req.body;
  try {
    await axios.put(`${API_BASE}/residents/update`, { id, firstname, lastname, age, room });
    res.redirect('/residents');
  } catch (e) {
    res.status(500).send('Error updating resident');
  }
});

app.post('/residents/:id/delete', requireLogin, async (req, res) => {
  const { id } = req.params;
  try {
    await axios.delete(`${API_BASE}/residents/delete`, { data: { id } });
    res.redirect('/residents');
  } catch (e) {
    res.status(500).send('Error deleting resident');
  }
});

const PORT = process.env.PORT || 8080;
app.listen(PORT, () => console.log(`Sprint 2 frontend running on http://localhost:${PORT}`));
