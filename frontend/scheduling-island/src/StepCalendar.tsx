import { useEffect, useMemo, useState } from "react";
import { locale, t } from "./i18n";
import {
  formatDayKey,
  isInMonth,
  monthGridDays,
  monthLabel,
  nextMonth,
  prevMonth,
  todayKey,
  ymd,
} from "./dateUtils";

type Props = {
  timezone: string;
  selectedDayKey: string | null;
  loading: boolean;
  slotsByDay: Record<string, Date[]>;
  monthAnchor: Date;
  onMonthChange: (anchor: Date) => void;
  onPickDay: (dayKey: string) => void;
};

export function StepCalendar({
  timezone,
  selectedDayKey,
  loading,
  slotsByDay,
  monthAnchor,
  onMonthChange,
  onPickDay,
}: Props) {
  const days = useMemo(() => monthGridDays(monthAnchor, timezone), [monthAnchor, timezone]);
  const today = useMemo(() => todayKey(timezone), [timezone]);
  const [keyboardFocus, setKeyboardFocus] = useState<string | null>(null);

  useEffect(() => {
    setKeyboardFocus(null);
  }, [monthAnchor]);

  return (
    <div>
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-lg font-semibold text-slate-900">{t.pickDate}</h2>
          <p className="mt-1 text-sm text-slate-600">
            {t.datesHint}{" "}
            <span className="font-medium">{timezone}</span>.
          </p>
        </div>
        <div className="flex items-center gap-1">
          <button
            type="button"
            onClick={() => onMonthChange(prevMonth(monthAnchor))}
            className="rounded-md border border-slate-300 px-2 py-1 text-sm hover:bg-slate-50"
            aria-label={t.previousMonth}
          >
            &larr;
          </button>
          <span className="px-3 text-sm font-medium tabular-nums">
            {monthLabel(monthAnchor, timezone)}
          </span>
          <button
            type="button"
            onClick={() => onMonthChange(nextMonth(monthAnchor))}
            className="rounded-md border border-slate-300 px-2 py-1 text-sm hover:bg-slate-50"
            aria-label={t.nextMonth}
          >
            &rarr;
          </button>
        </div>
      </div>

      <div className="mt-4 grid grid-cols-7 gap-1 text-center text-xs font-medium text-slate-500">
        {locale.weekdays.map((d) => (
          <div key={d} className="py-1">{d}</div>
        ))}
      </div>
      <div className="grid grid-cols-7 gap-1">
        {days.map((day) => {
          // Grid days are plain calendar dates, so they must not be shifted into
          // the selected time zone again.
          const key = ymd(day);
          const inMonth = isInMonth(key, monthAnchor, timezone);
          const slots = slotsByDay[key] ?? [];
          const hasSlots = slots.length > 0;
          const isPast = key < today;
          const isSelected = selectedDayKey === key;
          const disabled = !inMonth || isPast || !hasSlots;
          return (
            <button
              key={key}
              type="button"
              disabled={disabled}
              onClick={() => onPickDay(key)}
              onFocus={() => setKeyboardFocus(key)}
              className={`aspect-square rounded-md text-sm font-medium relative ${
                disabled
                  ? "text-slate-300 cursor-not-allowed"
                  : isSelected
                    ? "bg-summit-600 text-white"
                    : "bg-white border border-slate-200 text-slate-700 hover:border-summit-400 hover:text-summit-700"
              } ${keyboardFocus === key && !disabled ? "ring-2 ring-summit-300" : ""}`}
              aria-label={`${formatDayKey(key)}, ${hasSlots ? t.timesAvailable(slots.length) : t.noAvailability}`}
            >
              <span>{day.getDate()}</span>
              {hasSlots && inMonth && !isSelected && !isPast && (
                <span className="absolute bottom-1 left-1/2 -translate-x-1/2 h-1 w-1 rounded-full bg-summit-500" aria-hidden="true"></span>
              )}
            </button>
          );
        })}
      </div>

      {loading && (
        <p className="mt-4 text-sm text-slate-500">{t.loading}</p>
      )}
    </div>
  );
}
