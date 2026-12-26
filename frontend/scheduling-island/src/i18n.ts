import { enUS } from "date-fns/locale/en-US";
import { deAT } from "date-fns/locale/de-AT";
import type { Locale } from "date-fns";

export type Lang = "en" | "de";

// Every key is required in both languages: a missing one fails `tsc`.
type Strings = {
  steps: { type: string; date: string; time: string; details: string };
  loadError: string;
  slotTaken: string;
  checkFields: string;
  genericError: string;
  rescheduleNotice: string;
  changeType: string;
  changeDate: string;
  changeTime: string;
  noTypes: string;
  pickType: string;
  pickTypeHint: string;
  minutes: (n: number) => string;
  pickDate: string;
  datesHint: string;
  previousMonth: string;
  nextMonth: string;
  timesAvailable: (n: number) => string;
  noAvailability: string;
  loading: string;
  pickTime: string;
  timesIn: string;
  noTimes: string;
  name: string;
  email: string;
  company: string;
  phone: string;
  topic: string;
  topicPlaceholder: string;
  notes: string;
  notesPlaceholder: string;
  submit: string;
  submitting: string;
  booked: string;
  moved: string;
  /** Joins a formatted date and time, e.g. "Monday, January 4, 2027 at 09:00". */
  dateAndTime: (date: string, time: string) => string;
  /** Follows the appointment name on the confirmation screen. */
  bookedFor: (when: string) => string;
  emailOnItsWay: string;
  needChange: string;
  manageLink: string;
};

const en: Strings = {
  steps: { type: "Type", date: "Date", time: "Time", details: "Details" },
  loadError:
    "We couldn't load the booking calendar. Please refresh or use the contact form.",
  slotTaken: "That time was just booked. Please pick another.",
  checkFields: "Please double-check the highlighted fields.",
  genericError: "Something went wrong. Please try again.",
  rescheduleNotice: "You're rescheduling an existing booking. Pick a new time below.",
  changeType: "Change appointment type",
  changeDate: "Change date",
  changeTime: "Change time",
  noTypes:
    "No appointment types are currently bookable. Please use the contact form and we'll schedule with you directly.",
  pickType: "What would you like to book?",
  pickTypeHint: "Pick a meeting type to get started.",
  minutes: (n) => `${n} min`,
  pickDate: "Pick a date",
  datesHint: "Dates with availability are highlighted. Times shown in",
  previousMonth: "Previous month",
  nextMonth: "Next month",
  timesAvailable: (n) => (n === 1 ? "1 time available" : `${n} times available`),
  noAvailability: "no availability",
  loading: "Loading availability...",
  pickTime: "Pick a time",
  timesIn: "Times in:",
  noTimes: "No times left for this day. Pick another date.",
  name: "Name",
  email: "Email",
  company: "Company",
  phone: "Phone",
  topic: "Topic / service area",
  topicPlaceholder: "Choose one (optional)...",
  notes: "Notes",
  notesPlaceholder: "Anything we should know? Scope, urgency, environments...",
  submit: "Confirm booking",
  submitting: "Booking...",
  booked: "You're booked.",
  moved: "Booking moved.",
  dateAndTime: (date, time) => `${date} at ${time}`,
  bookedFor: (when) => `on ${when}.`,
  emailOnItsWay: "A confirmation email with a calendar invite is on its way.",
  needChange: "Need to make a change?",
  manageLink: "Manage your booking",
};

const de: Strings = {
  steps: { type: "Terminart", date: "Datum", time: "Uhrzeit", details: "Angaben" },
  loadError:
    "Der Kalender konnte nicht geladen werden. Bitte laden Sie die Seite neu oder nutzen Sie das Kontaktformular.",
  slotTaken:
    "Dieser Termin wurde soeben vergeben. Bitte wählen Sie einen anderen.",
  checkFields: "Bitte überprüfen Sie die markierten Felder.",
  genericError: "Etwas ist schiefgelaufen. Bitte versuchen Sie es erneut.",
  rescheduleNotice:
    "Sie verschieben einen bestehenden Termin. Wählen Sie unten eine neue Zeit.",
  changeType: "Terminart ändern",
  changeDate: "Datum ändern",
  changeTime: "Uhrzeit ändern",
  noTypes:
    "Derzeit können keine Termine gebucht werden. Bitte nutzen Sie das Kontaktformular, wir vereinbaren dann direkt einen Termin mit Ihnen.",
  pickType: "Was möchten Sie buchen?",
  pickTypeHint: "Wählen Sie zuerst eine Terminart.",
  minutes: (n) => `${n} Min.`,
  pickDate: "Datum wählen",
  datesHint: "Tage mit freien Terminen sind hervorgehoben. Zeitzone:",
  previousMonth: "Voriger Monat",
  nextMonth: "Nächster Monat",
  timesAvailable: (n) => (n === 1 ? "1 freier Termin" : `${n} freie Termine`),
  noAvailability: "keine freien Termine",
  loading: "Freie Termine werden geladen …",
  pickTime: "Uhrzeit wählen",
  timesIn: "Zeitzone:",
  noTimes: "An diesem Tag sind keine Termine mehr frei. Bitte wählen Sie ein anderes Datum.",
  name: "Name",
  email: "E-Mail",
  company: "Unternehmen",
  phone: "Telefon",
  topic: "Thema / Leistungsbereich",
  topicPlaceholder: "Bitte wählen (optional) …",
  notes: "Anmerkungen",
  notesPlaceholder: "Was sollten wir wissen? Umfang, Dringlichkeit, Umgebung …",
  submit: "Termin bestätigen",
  submitting: "Wird gebucht …",
  booked: "Ihr Termin ist gebucht.",
  moved: "Ihr Termin wurde verschoben.",
  dateAndTime: (date, time) => `${date} um ${time} Uhr`,
  bookedFor: (when) => `am ${when}.`,
  emailOnItsWay:
    "Eine Bestätigung mit Kalendereinladung ist per E-Mail unterwegs zu Ihnen.",
  needChange: "Möchten Sie etwas ändern?",
  manageLink: "Termin verwalten",
};

type LocaleSettings = {
  strings: Strings;
  dateFns: Locale;
  longDate: string;
  /** Day of the week the calendar starts on, 0 = Sunday. */
  weekStart: 0 | 1;
  weekdays: string[];
};

const LOCALES: Record<Lang, LocaleSettings> = {
  en: {
    strings: en,
    dateFns: enUS,
    longDate: "EEEE, MMMM d, yyyy",
    weekStart: 0,
    weekdays: ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
  },
  de: {
    strings: de,
    dateFns: deAT,
    longDate: "EEEE, d. MMMM yyyy",
    weekStart: 1,
    weekdays: ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"],
  },
};

// The server sets the language on the mount point; the browser is never asked.
const requested = document.getElementById("schedule-root")?.dataset.locale;

export const locale: LocaleSettings = LOCALES[requested === "de" ? "de" : "en"];
export const t: Strings = locale.strings;
