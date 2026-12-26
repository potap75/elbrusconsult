import type { AppointmentType, BookingFormState, Service } from "./types";
import { formatDateAndTime } from "./dateUtils";
import { t } from "./i18n";

type Props = {
  appointmentType: AppointmentType;
  slot: Date;
  timezone: string;
  form: BookingFormState;
  services: Service[];
  fieldErrors: Record<string, string[]>;
  submitting: boolean;
  errorMessage: string | null;
  onUpdate: (key: keyof BookingFormState, value: string) => void;
  onSubmit: () => void;
};

const inputClass =
  "mt-1 block w-full rounded-md border border-slate-300 bg-white px-3 py-2 text-slate-900 placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-summit-500 focus:border-summit-500";

export function StepDetails({
  appointmentType,
  slot,
  timezone,
  form,
  services,
  fieldErrors,
  submitting,
  errorMessage,
  onUpdate,
  onSubmit,
}: Props) {
  return (
    <form
      onSubmit={(e) => {
        e.preventDefault();
        onSubmit();
      }}
      className="grid grid-cols-1 md:grid-cols-2 gap-5"
      noValidate
    >
      <div className="md:col-span-2 rounded-md border border-summit-200 bg-summit-50 px-4 py-3 text-sm text-summit-900">
        <strong>{appointmentType.name}</strong> &middot;{" "}
        {t.minutes(appointmentType.duration_minutes)} &middot;{" "}
        {formatDateAndTime(slot, timezone)} ({timezone})
      </div>

      <div>
        <label className="block text-sm font-medium text-slate-700" htmlFor="sched-name">
          {t.name} <span className="text-rose-600">*</span>
        </label>
        <input
          id="sched-name"
          className={inputClass}
          type="text"
          required
          autoComplete="name"
          value={form.name}
          onChange={(e) => onUpdate("name", e.target.value)}
        />
        {fieldErrors.name?.[0] && (
          <p className="mt-1 text-sm text-rose-600">{fieldErrors.name[0]}</p>
        )}
      </div>

      <div>
        <label className="block text-sm font-medium text-slate-700" htmlFor="sched-email">
          {t.email} <span className="text-rose-600">*</span>
        </label>
        <input
          id="sched-email"
          className={inputClass}
          type="email"
          required
          autoComplete="email"
          value={form.email}
          onChange={(e) => onUpdate("email", e.target.value)}
        />
        {fieldErrors.email?.[0] && (
          <p className="mt-1 text-sm text-rose-600">{fieldErrors.email[0]}</p>
        )}
      </div>

      <div>
        <label className="block text-sm font-medium text-slate-700" htmlFor="sched-company">
          {t.company}
        </label>
        <input
          id="sched-company"
          className={inputClass}
          type="text"
          autoComplete="organization"
          value={form.company}
          onChange={(e) => onUpdate("company", e.target.value)}
        />
      </div>

      <div>
        <label className="block text-sm font-medium text-slate-700" htmlFor="sched-phone">
          {t.phone}
        </label>
        <input
          id="sched-phone"
          className={inputClass}
          type="tel"
          autoComplete="tel"
          value={form.phone}
          onChange={(e) => onUpdate("phone", e.target.value)}
        />
      </div>

      <div className="md:col-span-2">
        <label className="block text-sm font-medium text-slate-700" htmlFor="sched-service">
          {t.topic}
        </label>
        <select
          id="sched-service"
          className={inputClass}
          value={form.service}
          onChange={(e) => onUpdate("service", e.target.value)}
        >
          <option value="">{t.topicPlaceholder}</option>
          {services.map((s) => (
            <option key={s.id} value={String(s.id)}>{s.name}</option>
          ))}
        </select>
      </div>

      <div className="md:col-span-2">
        <label className="block text-sm font-medium text-slate-700" htmlFor="sched-notes">
          {t.notes}
        </label>
        <textarea
          id="sched-notes"
          className={inputClass}
          rows={4}
          placeholder={t.notesPlaceholder}
          value={form.notes}
          onChange={(e) => onUpdate("notes", e.target.value)}
        />
      </div>

      {errorMessage && (
        <div className="md:col-span-2 rounded-md border border-rose-300 bg-rose-50 px-4 py-3 text-rose-800">
          {errorMessage}
        </div>
      )}

      <div className="md:col-span-2 flex items-center justify-end">
        <button
          type="submit"
          disabled={submitting}
          className="inline-flex items-center rounded-md bg-summit-600 px-5 py-3 text-white font-semibold hover:bg-summit-700 disabled:cursor-not-allowed disabled:opacity-60"
        >
          {submitting ? t.submitting : t.submit}
        </button>
      </div>
    </form>
  );
}
