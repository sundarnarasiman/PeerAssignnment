import { Injectable, NotFoundException } from '@nestjs/common';
import { InjectRepository } from '@nestjs/typeorm';
import { Repository } from 'typeorm';
import { Customer } from '../entities/customer.entity';
import { Staff } from '../entities/staff.entity';
import * as bcrypt from 'bcrypt';

@Injectable()
export class UserDetailsServiceImpl implements UserDetailsService {
  constructor(
    @InjectRepository(Customer)
    private readonly customerRepository: Repository<Customer>,
    @InjectRepository(Staff)
    private readonly staffRepository: Repository<Staff>,
  ) {}

  async loadUserByUsername(anyUsername: string): Promise<User> {
    try {
      const customer = await this.customerRepository.findOne({ where: { email: anyUsername } });
      const staff = await this.staffRepository.findOne({ where: { username: anyUsername } });

      if (!customer && !staff) {
        throw new NotFoundException('Could not find user');
      }

      let builder = User.withUsername(anyUsername);

      if (staff) {
        builder.password(await bcrypt.hash(staff.password, 10));
        builder.roles(['ADMIN']);
      } else {
        builder.password(await bcrypt.hash(customer.customerId.toString(), 10));
        builder.roles(['USER']);
      }

      return builder.build();
    } catch (error) {
      throw new NotFoundException('Could not find user');
    }
  }
}