import { Injectable } from '@nestjs/common';
import { InjectRepository } from '@nestjs/typeorm';
import { Repository } from 'typeorm';
import { Inventory } from '../entities/inventory.entity';

@Injectable()
export class InventoryService {
  constructor(
    @InjectRepository(Inventory)
    private readonly inventoryRepository: Repository<Inventory>,
  ) {}

  async getAllInventory(): Promise<Inventory[]> {
    return this.inventoryRepository.find();
  }

  async getInventoriesById(id: number): Promise<Inventory> {
    return this.inventoryRepository.findOneBy({ inventoryId: id });
  }

  async deleteInventoryItemById(id: number): Promise<void> {
    await this.inventoryRepository.delete({ inventoryId: id });
  }

  async getInventoryCount(): Promise<number> {
    return this.inventoryRepository.count();
  }
}