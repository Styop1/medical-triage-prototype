
const translations = {
    en: {
        languageLabel: "Language",
        ageLabel: "Patient age",
        selectAge: "Select age",
        years: "years",
        symptomsLabel: "Describe your symptoms",
        placeholder: "For example: I have a headache and fever...",
        analyze: "Analyze symptoms",
        analyzing: "Analyzing...",
        result: "Analysis result",
        emergency: "Emergency assessment",
        urgent: "Urgent clinical review",
        routine: "Routine clinical review",
        unassessed: "Needs human review",
        emergencyMessage: "Potential emergency warning sign detected. Seek emergency medical help now; do not wait for routine booking.",
        urgentMessage: "Prompt clinical assessment is recommended. If symptoms are severe or worsening, seek emergency help.",
        routineMessage: "The system identified symptoms that may require medical attention. Consider consulting a healthcare professional.",
        unknownMessage: "The system could not confidently recognize your symptoms. Human review is required. This result does not mean that your condition is safe.",
        recognized: "Recognized symptoms",
        noSymptoms: "No symptoms confidently recognized.",
        booking: "Routine booking",
        allowed: "Allowed in demo",
        blocked: "Blocked",
        staff: "Staff alert",
        yes: "Yes",
        no: "No",
        queue: "Demo queue size",
        headache: "Headache",
        fever: "Fever",
        chest_pain: "Chest pain",
        difficulty_breathing: "Difficulty breathing",
        stroke_signs: "Signs of stroke",
        sore_throat: "Sore throat",
        alert: "Please describe your symptoms.",
        invalidAge: "Please select a valid age between 0 and 120.",
        connection: "Connection error",
        serverError: "Server error",
        checkServer: "Check that the FastAPI server is running."
    },

    ru: {
        languageLabel: "Язык",
        ageLabel: "Возраст пациента",
        selectAge: "Выберите возраст",
        years: "лет",
        symptomsLabel: "Опишите свои симптомы",
        placeholder: "Например: у меня болит голова и высокая температура...",
        analyze: "Анализировать симптомы",
        analyzing: "Анализ...",
        result: "Результат анализа",
        emergency: "Экстренная медицинская помощь",
        urgent: "Срочная медицинская оценка",
        routine: "Плановая медицинская оценка",
        unassessed: "Требуется проверка специалистом",
        emergencyMessage: "Обнаружены возможные признаки экстренного состояния. Немедленно обратитесь за экстренной медицинской помощью.",
        urgentMessage: "Рекомендуется как можно скорее пройти медицинскую оценку. Если симптомы сильные или ухудшаются, обратитесь за экстренной помощью.",
        routineMessage: "Система обнаружила симптомы, которые могут требовать медицинского внимания. Рекомендуется проконсультироваться с медицинским специалистом.",
        unknownMessage: "Система не смогла уверенно распознать симптомы. Требуется проверка специалистом. Это не означает, что ваше состояние безопасно.",
        recognized: "Распознанные симптомы",
        noSymptoms: "Не удалось уверенно распознать симптомы.",
        booking: "Обычная запись",
        allowed: "Разрешена в демо",
        blocked: "Заблокирована",
        staff: "Уведомление персонала",
        yes: "Да",
        no: "Нет",
        queue: "Размер демонстрационной очереди",
        headache: "Головная боль",
        fever: "Повышенная температура",
        chest_pain: "Боль в груди",
        difficulty_breathing: "Затруднённое дыхание",
        stroke_signs: "Признаки инсульта",
        sore_throat: "Боль в горле",
        alert: "Пожалуйста, опишите свои симптомы.",
        invalidAge: "Выберите корректный возраст от 0 до 120 лет.",
        connection: "Ошибка соединения",
        serverError: "Ошибка сервера",
        checkServer: "Проверьте, запущен ли сервер FastAPI."
    },

    hy: {
        languageLabel: "Լեզու",
        ageLabel: "Պացիենտի տարիքը",
        selectAge: "Ընտրեք տարիքը",
        years: "տարեկան",
        symptomsLabel: "Նկարագրեք ձեր ախտանիշները",
        placeholder: "Օրինակ՝ ունեմ գլխացավ և բարձր ջերմություն...",
        analyze: "Վերլուծել ախտանիշները",
        analyzing: "Վերլուծություն...",
        result: "Վերլուծության արդյունք",
        emergency: "Շտապ բժշկական օգնություն",
        urgent: "Անհետաձգելի բժշկական գնահատում",
        routine: "Պլանային բժշկական գնահատում",
        unassessed: "Անհրաժեշտ է մասնագետի գնահատում",
        emergencyMessage: "Հայտնաբերվել են հնարավոր արտակարգ վիճակի նշաններ։ Անմիջապես դիմեք շտապ բժշկական օգնության։",
        urgentMessage: "Խորհուրդ է տրվում հնարավորինս շուտ անցնել բժշկական գնահատում։ Եթե ախտանիշները ուժեղ են կամ վատթարանում են, դիմեք շտապ օգնության։",
        routineMessage: "Համակարգը հայտնաբերել է ախտանիշներ, որոնք կարող են բժշկական ուշադրություն պահանջել։ Խորհուրդ է տրվում խորհրդակցել բժշկական մասնագետի հետ։",
        unknownMessage: "Համակարգը չի կարողացել վստահորեն ճանաչել ախտանիշները։ Անհրաժեշտ է մասնագետի գնահատում։ Սա չի նշանակում, որ ձեր վիճակը անվտանգ է։",
        recognized: "Ճանաչված ախտանիշներ",
        noSymptoms: "Չհաջողվեց վստահորեն ճանաչել ախտանիշները։",
        booking: "Սովորական գրանցում",
        allowed: "Թույլատրված է դեմո տարբերակում",
        blocked: "Արգելափակված է",
        staff: "Անձնակազմի ծանուցում",
        yes: "Այո",
        no: "Ոչ",
        queue: "Դեմո հերթի չափը",
        headache: "Գլխացավ",
        fever: "Բարձր ջերմություն",
        chest_pain: "Կրծքավանդակի ցավ",
        difficulty_breathing: "Շնչառության դժվարացում",
        stroke_signs: "Կաթվածի նշաններ",
        sore_throat: "Կոկորդի ցավ",
        alert: "Խնդրում ենք նկարագրել ձեր ախտանիշները։",
        invalidAge: "Ընտրեք ճիշտ տարիք՝ 0-ից 120-ի սահմաններում։",
        connection: "Միացման սխալ",
        serverError: "Սերվերի սխալ",
        checkServer: "Ստուգեք՝ արդյոք FastAPI սերվերը գործարկված է։"
    }
};

const ageSelect = document.getElementById("age");
const languageSelect = document.getElementById("language");

function getLanguage(data = null) {
    const detected = data?.detected_language || data?.language;

    if (detected && translations[detected]) {
        return detected;
    }

    return languageSelect?.value || "en";
}

// Generate age options from 0 to 120
function populateAgeOptions(language = "en") {
    const t = translations[language] || translations.en;
    const previousAge = ageSelect.value;

    ageSelect.innerHTML = "";

    const placeholder = document.createElement("option");
    placeholder.value = "";
    placeholder.textContent = t.selectAge;
    placeholder.disabled = true;

    ageSelect.appendChild(placeholder);

    for (let age = 0; age <= 120; age++) {
        const option = document.createElement("option");
        option.value = age;
        option.textContent = `${age} ${t.years}`;
        ageSelect.appendChild(option);
    }

    ageSelect.value = previousAge;
    
    if (ageSelect.value === "") {
        placeholder.selected = true;
    }
}

// Translate interface
function updateInterface(language = "en") {
    const t = translations[language] || translations.en;

    const setText = (selector, value) => {
        const element = document.querySelector(selector);
        if (element) element.textContent = value;
    };

    setText('label[for="language"]', t.languageLabel);
    setText('label[for="age"]', t.ageLabel);
    setText('label[for="symptoms"]', t.symptomsLabel);

    const textarea = document.getElementById("symptoms");
    if (textarea) textarea.placeholder = t.placeholder;

    const button = document.getElementById("analyzeButton");
    if (button && !button.disabled) {
        button.textContent = t.analyze;
    }

    populateAgeOptions(language);

    const resultTitle = document.querySelector("#result h2");
    if (resultTitle) {
        resultTitle.textContent = t.result;
    }
}

populateAgeOptions("en");

if (languageSelect) {
    languageSelect.addEventListener("change", () => {
        updateInterface(languageSelect.value);
    });
}

updateInterface(languageSelect?.value || "en");

// Analyze symptoms
async function analyzeSymptoms() {
    const symptoms = document.getElementById("symptoms").value.trim();
    const ageValue = ageSelect.value;
    const button = document.getElementById("analyzeButton");
    const result = document.getElementById("result");
    const language = getLanguage();
    const t = translations[language];

    if (!symptoms) {
        alert(t.alert);
        return;
    }

    if (ageValue === "") {
        alert(t.invalidAge);
        return;
    }

    const age = Number(ageValue);

    if (!Number.isInteger(age) || age < 0 || age > 120) {
        alert(t.invalidAge);
        return;
    }

    button.disabled = true;
    button.textContent = t.analyzing;

    result.classList.remove("hidden");
    document.getElementById("message").textContent = t.analyzing;

    try {
        const response = await fetch("/triage", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                symptoms: symptoms,
                age: age
            })
        });

        let data;

        try {
            data = await response.json();
        } catch {
            throw new Error("Invalid server response");
        }

        if (!response.ok) {
            const detail = data?.detail;

            throw new Error(
                typeof detail === "string"
                    ? detail
                    : t.serverError
            );
        }

        displayResult(data);
        await loadAlerts();

    } catch (error) {
        const isNetworkError = error instanceof TypeError;

        document.getElementById("priority").textContent =
            isNetworkError ? t.connection : t.serverError;

        document.getElementById("priorityLabel").textContent = "";

        document.getElementById("message").textContent =
            isNetworkError
                ? t.checkServer
                : error.message;

    } finally {
        button.disabled = false;
        button.textContent = t.analyze;
    }
}

// Display triage result
function displayResult(data) {
    const language = getLanguage(data);
    const t = translations[language];

    const result = document.getElementById("result");
    const priority = data.priority || "UNASSESSED";

    result.className = "result-card";
    result.classList.remove("hidden");

    document.querySelector("#result h2").textContent = t.result;

    const labels = {
        P1: t.emergency,
        P2: t.urgent,
        P3: t.routine,
        UNASSESSED: t.unassessed
    };

    const messages = {
        P1: t.emergencyMessage,
        P2: t.urgentMessage,
        P3: t.routineMessage,
        UNASSESSED: t.unknownMessage
    };

    document.getElementById("priority").innerHTML = `
        <span class="priority-badge priority-${escapeHTML(priority)}">
            ${escapeHTML(priority)}
        </span>
    `;

    document.getElementById("priorityLabel").textContent =
        labels[priority] || t.unassessed;

    document.getElementById("message").textContent =
        messages[priority] || t.unknownMessage;

    document.querySelector("#result .result-details h3").textContent =
        t.recognized;

    const symptoms = data.recognized_symptoms || [];

    const symptomHTML = symptoms.length
        ? symptoms.map(item => {
            const translatedName = t[item.key] || item.name || "";

            return `<li>${escapeHTML(translatedName)}
                — SNOMED demo ID: ${escapeHTML(item.snomed_ct_demo_id)}</li>`;
        }).join("")
        : `<li>${escapeHTML(t.noSymptoms)}</li>`;

    document.getElementById("symptomList").innerHTML = symptomHTML;

    document.getElementById("bookingStatus").textContent =
        t.booking + ": " +
        (data.booking_allowed ? t.allowed : t.blocked);

    document.getElementById("alertStatus").textContent =
        t.staff + ": " +
        (data.staff_alert
            ? t.yes + " — " + (data.staff_alert_status || "QUEUED_DEMO")
            : t.no);

    document.getElementById("alertStatus").textContent +=
        " | " + t.queue + ": " + (data.alert_queue_size ?? 0);
}

// Load simulated staff alerts
async function loadAlerts() {
    try {
        const response = await fetch("/alerts");

        if (!response.ok) {
            throw new Error("Could not load alerts");
        }

        const data = await response.json();
        console.log("Simulated staff queue:", data);

    } catch (error) {
        console.error(error);
    }
}

// Prevent HTML injection
function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}
