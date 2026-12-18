import { Pipe, PipeTransform } from '@angular/core';

@Pipe({
  name: 'fechaOpera',
  standalone: true,
})
export class FechaOperaPipe implements PipeTransform {
  transform(valor: string | null | undefined): string {
    if (!valor) return '';

    const texto = valor.trim().replace('T', ' ');
    if (!texto) return '';
    const partesFechaHora = texto.split(/\s+/);
    const partesFecha = partesFechaHora[0].split('-');
    if (partesFecha.length !== 3) return valor;

    const [anio, mes, dia] = partesFecha;
    const fecha = `${dia.padStart(2, '0')}/${mes.padStart(2, '0')}/${anio}`;
    const hora = partesFechaHora[1]?.slice(0, 5);
    return hora ? `${fecha} · ${hora}` : fecha;
  }
}
