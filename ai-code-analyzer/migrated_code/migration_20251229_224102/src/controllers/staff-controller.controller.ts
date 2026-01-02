import { Controller, Get, Param } from '@nestjs/common';
import { StaffService } from '../services/staff.service';
import { CustomerService } from '../services/customer.service';
import { InventoryService } from '../services/inventory.service';

@Controller('staff')
export class StaffController {
  constructor(
    private readonly staffService: StaffService,
    private readonly customerService: CustomerService,
    private readonly inventoryService: InventoryService,
  ) {}

  @Get('/owner')
  async currentUser() {
    try {
      const username = 'currentUsername'; // Replace with actual method to get current user
      const staff = await this.staffService.getStaffByUsername(username);
      const customerCount = await this.customerService.getCustomerCount();
      const inventoryCount = await this.inventoryService.getInventoryCount();

      return { staff, customers: customerCount, inventory: inventoryCount };
    } catch (error) {
      throw new Error('Failed to retrieve data');
    }
  }
}