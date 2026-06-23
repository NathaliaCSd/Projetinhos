async function fetchWeather() {
    let searchInput = document.getElementById("search").value;
    const weatherDataSection = document.getElementById("weather-data");
    weatherDataSection.style.display = "block";
    const apiKey = "8e1068de744aff014ee6bc03ef8c74c4";

    if (searchInput == "") {
        weatherDataSection.innerHTML = `
        <div>
        <h2>Entrada vazia!"</h2>
        <p>Por favor, insira uma cidade válida.</p>
        </div>
        `;
        return;
    }

    async function getLonAndLat() {
        const codigo_pais = 55;
        const geocodeURL = `https://api.openweathermap.org/geo/1.0/direct?q=${searchInput.replace(" ", "%20")},${codigo_pais}&limit=1&appid=${apiKey}`;

        const response = await fetch(geocodeURL);
        if (!response.ok) {
            console.log("Nao foi possivel obter as coordenadas");
            return;
        }
        const data = await response.json();

        if (data.length == 0) {
            console.log("Erro");
            weatherDataSection.innerHTML = `
            <div>
            <h2>Entrada inválida</h2>
            <p>Insira uma cidade válida.</p>
            </div>
            `;
            return;
        } else {
            return data[0];

        }
    }

    async function getWeatherData(lon, lat) {
        const weatherURL = `https://api.openweathermap.org/data/2.5/weather?lat=${lat}&lon=${lon}&appid=${apiKey}`;

        const response = await fetch(weatherURL);
        if (!response.ok) {
            console.log("Nao foi possivel obter as coordenadas");
            return;
        }

        const data = await response.json();

        weatherDataSection.style.display = "flex";
        weatherDataSection.innerHTML = `
            <img src="https://openweathermap.org/img/wn/${data.weather[0].icon}.png" alt="${data.weather[0].description}" width="100" />
            <div>
            <h2>${data.name}</h2>
            <p>Temperatura: ${Math.round(data.main.temp - 273.15)}°C</p>
            <p>Condicao: ${data.weather[0].description} </p>
            </div>
            `
    }

    document.getElementById("search").value = "";
    const geocodeData= await getLonAndLat();
    getWeatherData(geocodeData.lon, geocodeData.lat);
}