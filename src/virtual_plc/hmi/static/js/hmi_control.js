function writeCoil(index, value) {
    fetch(`/api/coil/${index}/${value}`, {
        method: 'POST'
    })
    .then(response => response.json())
    .then(data => console.log(data))
    .catch(error => console.error('Error:', error));
}

function writeRegister(index, value) {
    fetch(`/api/register/${index}/${value}`, {
        method: "POST"
    })
    .then(response => response.json())
    .then(data => console.log(data))
    .catch(error => console.error('Error:', error));
}

function refreshState() {
    fetch('/api/state')
    .then(response => response.json())
    .then(data => {
        updateCoils(data.coils);
        updateRegisters(data.registers);
    });
}

function updateCoils(coils) {
    const div = document.getElementById('coils');
    div.innerHTML = '';

    coils.forEach((coil, index) => {
        const box = document.createElement('div');
        box.className = 'coil ' + (coil ? 'on' : 'off');
        box.innerText = index;

        box.onclick = () => writeCoil(index, coil ? 0 : 1);

        div.appendChild(box);
    });
}

function updateRegisters(registers) {
    const div = document.getElementById('registers');
    div.innerHTML = '';

    registers.forEach((register, index) => {
        const row = document.createElement('div');
        row.innerHTML = `
            REGISTER ${index}: ${register}"
            <input type="range" min= "0.0" max="1000.0" value="${register}"
                oninput="writeRegister(${index}, this.value)">
        `;
        div.appendChild(row);
    });
}