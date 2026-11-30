import type { DoseCodigo } from "./dose";

export type Vacinacao = {
    id: string;
    usuario: string;
    vacina: string;
    vacina_nome: string;
    data_aplicacao: string;
    dose: DoseCodigo;
    dose_display: string;
}
