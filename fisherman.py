const express = require('express');
const axios = require('axios');
const cors = require('cors');

const app = express();

app.use(cors());
app.use(express.json());

// Fake DB
const vehicleDB = {
    'DL01AB1234': {
        registration: 'DL01AB1234',
        owner_name: 'RAHUL KUMAR',
        mobile: '9876543210',
        address: 'H.NO. 123, GALI NO. 5, DELHI',
        chassis: 'MA3BME54S00234567',
        engine: 'D13B0734567',
        rc_valid: '2026-04-15',
        insurance: 'VALID TILL 2025-12-31',
        fitness: 'VALID TILL 2027-03-20'
    }
};

//  CLEAN API ROUTE
app.get('/aryan-api/vehicle/:regno', async (req, res) => {
    try {
        const { regno } = req.params;
        const normalizedRegno = regno.toUpperCase().replace(/[^A-Z0-9]/g, '');

        let vehicleData = await fetchFromRTO(normalizedRegno);

        if (!vehicleData) {
            vehicleData = vehicleDB[normalizedRegno];
        }

        if (!vehicleData) {
            return res.status(404).json({
                success: false,
                message: 'Vehicle not found'
            });
        }

        return res.json({
            success: true,
            data: vehicleData
        });

    } catch (error) {
        return res.status(500).json({
            success: false,
            error: error.message
        });
    }
});

async function fetchFromRTO(regno) {
    try {
        const response = await axios.post(
            'https://parivahan.gov.in/rcdlstatus/',
            { rcNumber: regno }
        );
        return null;
    } catch {
        return null;
    }
}

app.listen(3000, () => {
    console.log('Aryan API running');
    console.log('Use: /aryan-api/vehicle/DL01AB1234');
});