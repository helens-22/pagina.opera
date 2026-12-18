import { ComponentFixture, TestBed } from '@angular/core/testing';
import { DetallesConcierto } from './detalles-concierto';

describe('DetallesConcierto', () => {
  let component: DetallesConcierto;
  let fixture: ComponentFixture<DetallesConcierto>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [DetallesConcierto],
    }).compileComponents();

    fixture = TestBed.createComponent(DetallesConcierto);
    component = fixture.componentInstance;
    await fixture.whenStable();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
