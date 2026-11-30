import type { DoseCodigo } from "../types";

export const DOSE_OPTIONS: { value: DoseCodigo; label: string }[] = [
  { value: '1_DOSE', label: '1ª Dose' },
  { value: '2_DOSE', label: '2ª Dose' },
  { value: '3_DOSE', label: '3ª Dose' },
  { value: '1_REFORCO', label: '1º Reforço' },
  { value: '2_REFORCO', label: '2º Reforço' },
  { value: 'DOSE_UNICA', label: 'Dose Única' },
]