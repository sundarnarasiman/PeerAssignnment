import { Injectable } from '@nestjs/common';
import { Repository, EntityRepository } from 'typeorm';
import { Customer } from '../entities/customer.entity';

@EntityRepository(Customer)
@Injectable()
export class CustomerRepository extends Repository<Customer> {
  async getCustomerByCredentials(username: string, password: number): Promise<Customer | undefined> {
    try {
      return await this.findOne({ where: { email: username, customerId: password } });
    } catch (error) {
      throw new Error('Error fetching customer by credentials');
    }
  }

  async getCustomerByUsername(username: string): Promise<Customer | undefined> {
    try {
      return await this.findOne({ where: { email: username } });
    } catch (error) {
      throw new Error('Error fetching customer by username');
    }
  }

  async getCustomersByFirstName(firstName: string): Promise<Customer[]> {
    try {
      return await this.find({ where: { firstName } });
    } catch (error) {
      throw new Error('Error fetching customers by first name');
    }
  }

  async getCustomersByLastName(lastName: string): Promise<Customer[]> {
    try {
      return await this.find({ where: { lastName } });
    } catch (error) {
      throw new Error('Error fetching customers by last name');
    }
  }

  async getCustomersByFullName(firstName: string, lastName: string): Promise<Customer[]> {
    try {
      return await this.find({ where: { firstName, lastName } });
    } catch (error) {
      throw new Error('Error fetching customers by full name');
    }
  }

  async getCustomerByCustomerId(id: number): Promise<Customer | undefined> {
    try {
      return await this.findOne(id);
    } catch (error) {
      throw new Error('Error fetching customer by ID');
    }
  }

  async getCustomerByEmail(email: string): Promise<Customer | undefined> {
    try {
      return await this.findOne({ where: { email } });
    } catch (error) {
      throw new Error('Error fetching customer by email');
    }
  }

  async getCustomerCount(): Promise<number> {
    try {
      const count = await this.count();
      return count;
    } catch (error) {
      throw new Error('Error counting customers');
    }
  }
}