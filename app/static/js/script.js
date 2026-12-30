/*
========================================================
AI Smart Attendance System
Dashboard JavaScript
========================================================
*/

/*
--------------------------------------------------------
Display Today's Date
--------------------------------------------------------
*/

const todayDate = document.getElementById("todayDate");

if (todayDate) {

    const options = {

        weekday: "long",
        year: "numeric",
        month: "long",
        day: "numeric"

    };

    todayDate.innerHTML =
        new Date().toLocaleDateString(
            "en-IN",
            options
        );

}

/*
--------------------------------------------------------
Display Greeting
--------------------------------------------------------
*/

const greeting = document.getElementById("greeting");

if (greeting) {

    const hour = new Date().getHours();

    let message = "";

    if (hour < 12) {

        message = "Good Morning ☀️";

    }

    else if (hour < 17) {

        message = "Good Afternoon 🌤️";

    }

    else {

        message = "Good Evening 🌙";

    }

    greeting.innerHTML = `${message}, Admin 👋`;

}

console.log("Dashboard Loaded Successfully");