import { TestBed } from '@angular/core/testing';
import { ServicioConciertos } from './servicio-conciertos';

describe('ServicioConciertos', () => {
  let service: ServicioConciertos;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(ServicioConciertos);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
