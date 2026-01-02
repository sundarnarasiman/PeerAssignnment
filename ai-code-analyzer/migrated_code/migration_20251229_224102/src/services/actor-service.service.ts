import { Injectable } from '@nestjs/common';
import { InjectRepository } from '@nestjs/typeorm';
import { Repository } from 'typeorm';
import { Actor } from '../entities/actor.entity';

@Injectable()
export class ActorService {
  constructor(
    @InjectRepository(Actor)
    private readonly actorRepository: Repository<Actor>,
  ) {}

  async getAllActors(): Promise<Actor[]> {
    return this.actorRepository.find();
  }

  async getActorByID(id: number): Promise<Actor> {
    return this.actorRepository.findOneBy({ actorId: id });
  }

  async getActorsByFullName(firstName: string, lastName: string): Promise<Actor[]> {
    return this.actorRepository.findBy({ firstName, lastName });
  }

  async getActorsByFirstName(firstName: string): Promise<Actor[]> {
    return this.actorRepository.findBy({ firstName });
  }

  async getActorsByLastName(lastName: string): Promise<Actor[]> {
    return this.actorRepository.findBy({ lastName });
  }

  async getActorFullNameFromID(id: number): Promise<string> {
    const actor = await this.getActorByID(id);
    if (!actor) {
      throw new Error('Actor not found');
    }
    return `${actor.firstName} ${actor.lastName}`;
  }
}