import { Injectable } from '@nestjs/common';
import { Repository, EntityRepository } from 'typeorm';
import { Rental } from '../entities/rental.entity';

@EntityRepository(Rental)
@Injectable()
export class RentalRepository extends Repository<Rental> {
    async findAll(): Promise<Rental[]> {
        try {
            return await this.find();
        } catch (error) {
            throw new Error(`Error fetching rentals: ${error.message}`);
        }
    }

    async findById(id: number): Promise<Rental | undefined> {
        try {
            return await this.findOne(id);
        } catch (error) {
            throw new Error(`Error finding rental by ID: ${error.message}`);
        }
    }

    async save(rental: Rental): Promise<Rental> {
        try {
            return await this.save(rental);
        } catch (error) {
            throw new Error(`Error saving rental: ${error.message}`);
        }
    }

    async deleteById(id: number): Promise<void> {
        try {
            await this.delete(id);
        } catch (error) {
            throw new Error(`Error deleting rental by ID: ${error.message}`);
        }
    }

    async getRentalByCustomerId(customerId: number): Promise<Rental[]> {
        try {
            return await this.manager.query(
                'SELECT * FROM rental r INNER JOIN customer c ON r.customer_id = c.customer_id WHERE c.customer_id = :customerId',
                { customerId },
            );
        } catch (error) {
            throw new Error(`Error fetching rentals by customer ID: ${error.message}`);
        }
    }

    async getRentalByRentalId(id: number): Promise<Rental | undefined> {
        try {
            return await this.findOne(id);
        } catch (error) {
            throw new Error(`Error finding rental by rental ID: ${error.message}`);
        }
    }
}