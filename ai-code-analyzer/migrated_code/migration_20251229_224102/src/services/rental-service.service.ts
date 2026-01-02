import { Injectable } from '@nestjs/common';
import { InjectRepository } from '@nestjs/typeorm';
import { Repository } from 'typeorm';
import { Rental } from '../entities/rental.entity';

@Injectable()
export class RentalService {
  constructor(
    @InjectRepository(Rental)
    private readonly rentalRepository: Repository<Rental>,
  ) {}

  async getRentalsByCustomer(id: number): Promise<Rental[]> {
    return this.rentalRepository.find({ where: { customerId: id } });
  }

  async addRental(inventoryId: number, customerId: number, returnDate: Date): Promise<void> {
    const rentalDate = new Date();
    const rental = this.rentalRepository.create({
      inventoryId,
      customerId,
      rentalDate,
      lastUpdate: rentalDate,
      returnDate,
      staffId: 1, // requires default value
    });
    await this.rentalRepository.save(rental);
  }
}