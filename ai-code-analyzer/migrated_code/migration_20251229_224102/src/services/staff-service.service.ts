import { Injectable } from '@nestjs/common';
import { InjectRepository } from '@nestjs/typeorm';
import { Repository } from 'typeorm';
import { Staff } from '../entities/staff.entity';

@Injectable()
export class StaffService {
  constructor(
    @InjectRepository(Staff)
    private readonly staffRepository: Repository<Staff>,
  ) {}

  async getAllStaff(): Promise<Staff[]> {
    try {
      return await this.staffRepository.find();
    } catch (error) {
      throw new Error('Failed to retrieve all staff');
    }
  }

  async getStaffByUsername(username: string): Promise<Staff> {
    try {
      const staff = await this.staffRepository.findOne({ where: { username } });
      if (!staff) {
        throw new Error(`Staff with username ${username} not found`);
      }
      return staff;
    } catch (error) {
      throw new Error('Failed to retrieve staff by username');
    }
  }
}