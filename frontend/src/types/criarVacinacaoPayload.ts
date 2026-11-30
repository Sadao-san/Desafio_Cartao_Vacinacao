import type { DoseCodigo } from "./dose";

export type CriarVacinacaoPayload = {
    usuario: string;
    vacina: string;
    data_aplicacao: string;
    dose: DoseCodigo;
}