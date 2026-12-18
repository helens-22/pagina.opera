import { Component, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute, Router } from '@angular/router';
import { Reserva } from '../model/reserva';
import { ServicioConciertos } from '../servicio-conciertos';

@Component({
  imports: [FormsModule],
  selector: 'app-registro-reserva',
  styleUrl: './registro-reserva.css',
  templateUrl: './registro-reserva.html',
})
export class RegistroReserva {
  id_concierto = -1;
  reserva = new Reserva();
  error = '';

  private activatedRoute = inject(ActivatedRoute);
  private router = inject(Router);
  private servicioConciertos = inject(ServicioConciertos);

  ngOnInit(): void {
    this.id_concierto = Number(this.activatedRoute.snapshot.paramMap.get('id'));
  }

  registrarReserva(): void {
    this.error = '';
    this.servicioConciertos.registrarReserva(this.reserva, this.id_concierto).subscribe({
      next: respuesta => {
        if (respuesta !== 'ok') {
          this.error = respuesta;
          return;
        }

        alert('Reserva completada');
        this.router.navigate(['conciertos']);
      },
      error: () => {
        this.error = 'No se pudo guardar la reserva. Inténtalo de nuevo.';
      }
    });
  }

  volver(): void {
    this.router.navigate(['detalles-concierto', this.id_concierto]);
  }
}
