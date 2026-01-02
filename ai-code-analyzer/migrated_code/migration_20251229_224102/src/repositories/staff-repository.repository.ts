import { Injectable } from '@nestjs/common';
import { Repository, EntityRepository } from 'typeorm';
import { Staff } from '../entities/staff.entity';

@EntityRepository(Staff)
@Injectable()
export class StaffRepository extends Repository<Staff> {
  async getStaffByUsername(username: string): Promise<Staff | undefined> {
    try {
      return await this.findOne({ where: { username } });
    } catch (error) {
      throw new Error(`Error fetching staff by username: ${error.message}`);
    }
  }
}